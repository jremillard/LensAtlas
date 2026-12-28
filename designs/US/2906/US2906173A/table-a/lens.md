# Camera lens, 5 elements, 100 mm, f/4

- lens: US2906173A/table-a
- source: US2906173A
- example: Table A, page 2 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "High-speed telephoto objective". It has 5 elements with spherical
surfaces only. The focal length is 100 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 8.14 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.99 | 5.3 | 1.5891 / 61.2 | element 1 |
| 2 | 68.52 | 0.58 | air |  |
| 3 | 25.99 | 7.35 | 1.4875 / 70 | element 2 |
| 4 | -1122.44 | 5.29 | 1.6477 / 33.9 | element 3 |
| 5 | 20.73 | 16.14 | air |  |
| 6 | -14.7 | 1.06 | 1.6134 / 57.3 | element 4 |
| 7 | -22.99 | 1.19 | air |  |
| 8 | -281.02 | 2.05 | 1.7215 / 29.3 | element 5 |
| 9 | -49.11 | 47.1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Table A |
| bf | paraxial focus from the last surface of the table |  | 47.1 | mm | 0.188 | printed | the lens table of Table A |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02906173-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
