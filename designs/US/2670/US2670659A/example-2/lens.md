# Camera lens, 5 elements, 1 mm, f/5.5

- lens: US2670659A/example-2
- source: US2670659A
- example: Example 2, page 3 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.5
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Modified gauss-type photographic objective formed of four components
arranged in twogroups". It has 5 elements with spherical surfaces only. The focal length is 1 mm at
f/5.5, with a half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 0.07302 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.23539 | 0.05347 | 1.59142 / 58.4 | element 1 |
| 2 | 0.47846 | 0.00164 | air |  |
| 3 | 0.23539 | 0.01601 | 1.728 / 28.4 | element 2 |
| 4 | 0.17538 | 0.12303 | air |  |
| 5 | -0.23539 | 0.01177 | 1.51443 / 54.7 | element 3 |
| 6 | 1.01977 | 0.05243 | 1.65953 / 57 | element 4 |
| 7 | -0.20191 | 0.00779 | air |  |
| 8 | -0.17538 | 0.01601 | 1.60266 / 38.4 | element 5 |
| 9 | -0.23539 | 0.8447 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 2 |
| bf | paraxial focus from the last surface of the table |  | 0.8447 | mm | 0.006 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02670659-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 8: 1.60266 here, 1.59551 or 1.59551
  there.
