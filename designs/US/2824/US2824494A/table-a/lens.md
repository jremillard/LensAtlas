# Camera lens, 6 elements, 100 mm, f/2

- lens: US2824494A/table-a
- source: US2824494A
- example: Table A, page 2 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Optical objective system with interchangeable elements for
focallength variations". It has 6 elements with spherical surfaces only. The focal length is 100 mm
at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 10.21 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.83 | 6.71 | 1.67003 / 47.2 | element 1 |
| 2 | 156.25 | 1.27 | air |  |
| 3 | 39.67 | 8.93 | 1.69347 / 53.5 | element 2 |
| 4 | 168.32 | 3.52 | 1.66446 / 35.9 | element 3 |
| 5 | 25.89 | 21.21 | air |  |
| 6 | -30.2 | 3.17 | 1.6398 / 34.6 | element 4 |
| 7 | 90.18 | 11.88 | 1.65844 / 50.8 | element 5 |
| 8 | -41.87 | 0.21 | air |  |
| 9 | 2359.37 | 5.25 | 1.74472 / 44.7 | element 6 |
| 10 | -77.24 | 72.4 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Table A |
| bf | paraxial focus from the last surface of the table |  | 72.4 | mm | 0.29 | printed | the lens table of Table A |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02824494-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
