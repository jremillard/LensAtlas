# Camera lens, 9 elements, 161.7 mm, f/4.5

- lens: US2824493A/table-b
- source: US2824493A
- example: Table B, page 3 of the PDF
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 161.7
- f_number: 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Optical system having interchangeable elements for varying its focal
length". It has 9 elements with spherical surfaces only. The focal length is 161.7 mm at f/4.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: -0.9454 behind surface 10, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.43 | 14.08 | 1.62041 / 60.3 | element 1 |
| 2 | 336.81 | 0.21 | air |  |
| 3 | 107.61 | 19.06 | 1.62041 / 60.3 | element 2 |
| 4 | -374.06 | 4.22 | 1.76182 / 26.5 | element 3 |
| 5 | 262.27 | 0.21 | air |  |
| 6 | 52.1 | 23 | 1.62041 / 60.3 | element 4 |
| 7 | 31.02 | 15.83 | air |  |
| 8 | 131.98 | 4.81 | 1.69347 / 53.5 | element 5 |
| 9 | 28.47 | 7.7 | 1.53172 / 48.9 | element 6 |
| 10 | 125.71 | 14.77 | air |  |
| 11 | -30.2 | 3.17 | 1.6398 / 34.6 | element 7 |
| 12 | 90.18 | 11.88 | 1.65844 / 50.8 | element 8 |
| 13 | -41.87 | 0.21 | air |  |
| 14 | 2359.37 | 5.25 | 1.74472 / 44.7 | element 9 |
| 15 | -77.24 | 72.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 161.7 | mm | 0.647 | printed | the lens table of Table B |
| bf | paraxial focus from the last surface of the table |  | 72.2 | mm | 0.289 | printed | the lens table of Table B |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02824493-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The distance is negative because the stop of the Zemax file is a plane 0.9454 in front of the
  vertex of surface 10. A real diaphragm stands in the air space.
