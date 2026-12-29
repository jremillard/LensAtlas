# Camera lens, 6 elements, 100 mm, f/3.5

- lens: US2959100A/example-1
- source: US2959100A
- example: Example 1, page 2 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Wide angle photographic objective". It has 6 elements with spherical
surfaces only. The focal length is 100 mm at f/3.5, with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 19.15 behind surface 8, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 193 | 4.2 | 1.6228 / 56.9 | element 1 |
| 2 | 62.434 | 58 | air |  |
| 3 | -350 | 10 | 1.62536 / 35.6 | element 2 |
| 4 | -227 | 38.5 | air |  |
| 5 | 122 | 8.5 | 1.61272 / 58.6 | element 3 |
| 6 | -143.716 | 0.5 | air |  |
| 7 | 58.8 | 6 | 1.62536 / 35.6 | element 4 |
| 8 | 105.562 | 16 | air |  |
| 9 | -100 | 6.6 | 1.7552 / 27.5 | element 5 |
| 10 | 65.5 | 8 | air |  |
| 11 | infinity | 10 | 1.6172 / 54 | element 6 |
| 12 | -52.344 | 125.842 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 125.842 | mm | 0.503 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02959100-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 10: 65.5 here, 63.4236 there.
- The distance is longer than the space because the stop of the Zemax file is a plane 3.15 behind
  the vertex of surface 9. A real diaphragm stands in the air space.
