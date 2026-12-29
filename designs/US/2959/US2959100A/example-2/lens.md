# Camera lens, 6 elements, 100 mm, f/2.5

- lens: US2959100A/example-2
- source: US2959100A
- example: Example 2, page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.5
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Wide angle photographic objective". It has 6 elements with spherical
surfaces only. The focal length is 100 mm at f/2.5, with a half field of 32.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 2.268 behind surface 8, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 350 | 4 | 1.51812 / 65.2 | element 1 |
| 2 | 78.9 | 30 | air |  |
| 3 | infinity | 7 | 1.62536 / 35.6 | element 2 |
| 4 | -400 | 17 | air |  |
| 5 | 110.36 | 7 | 1.744 / 44.9 | element 3 |
| 6 | -590 | 0.2 | air |  |
| 7 | 62.7 | 7 | 1.69347 / 53.5 | element 4 |
| 8 | 140 | 11.3 | air |  |
| 9 | -95.4 | 5.5 | 1.69895 / 30 | element 5 |
| 10 | 53.06 | 13 | air |  |
| 11 | 375 | 10 | 1.6516 / 58.5 | element 6 |
| 12 | -49.984 | 102.209 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 2 |
| bf | paraxial focus from the last surface of the table |  | 102.209 | mm | 0.409 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02959100-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 8: 11.3 here, 10.3 there.
- The space around the stop is a little different in the Zemax file. The stop is put at the same
  fraction of the printed space.
