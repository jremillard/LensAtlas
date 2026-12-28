# Wide-angle lens, 5 elements, 194.5 mm, f/5.6

- lens: US2116264A/example-1
- source: US2116264A
- example: Example 1 (the only one), page 2 of the PDF
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 194.5
- f_number: 5.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens from the patent "Objective suitable for photographic purposes". It has 5 elements
with spherical surfaces only. The focal length is 194.5 mm at f/5.6, with a half field of 50
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 21.06 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.15 | 14.33 | 1.6202 / 60.4 | element 1 |
| 2 | 54.15 | 0.06 | air |  |
| 3 | 29.45 | 1.61 | 1.7174 / 29.5 | element 2 |
| 4 | 23.75 | 40.56 | air |  |
| 5 | -23.75 | 1.61 | 1.7174 / 29.5 | element 3 |
| 6 | -29.45 | 0.06 | air |  |
| 7 | -55.65 | 6.2 | 1.6202 / 60.4 | element 4 |
| 8 | -44.05 | 0.06 | air |  |
| 9 | -47.9 | 10.7 | 1.6202 / 60.4 | element 5 |
| 10 | -38.95 | 152.9768 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 194.5 | mm | 0.778 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02116264-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent prints the radii without signs. The signs are those of the Zemax file; the printed
  focal length follows with them.
