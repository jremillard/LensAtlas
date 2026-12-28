# Camera lens, 8 elements, 100 mm, f/0.95

- lens: US2897724A/example-1
- source: US2897724A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 0.95
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Large-aperture objective". It has 8 elements with spherical surfaces
only. The focal length is 100 mm at f/0.95.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 17.55 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 172 | 14.93 | 1.72275 / 37.8 | element 1 |
| 2 | 763.9 | 0.77 | air |  |
| 3 | 75.81 | 28.56 | 1.69116 / 54 | element 2 |
| 4 | 2029 | 4.95 | 1.59551 / 39 | element 3 |
| 5 | 46.06 | 34.55 | air |  |
| 6 | -44.59 | 4.95 | 1.68375 / 31.3 | element 4 |
| 7 | 174.7 | 31.78 | 1.69689 / 55.45 | element 5 |
| 8 | -67.79 | 0.77 | air |  |
| 9 | 261.4 | 14.66 | 1.69689 / 55.45 | element 6 |
| 10 | -324.4 | 0.77 | air |  |
| 11 | 107.5 | 19.19 | 1.69689 / 55.45 | element 7 |
| 12 | -154.1 | 3.07 | 1.7211 / 28.9 | element 8 |
| 13 | -959.7 | 61.84 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 61.84 | mm | 0.247 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02897724-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 6: 1.68375 here, 1.68893 there.
