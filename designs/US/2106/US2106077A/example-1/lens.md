# Camera lens, 7 elements, 100 mm, f/1.9

- lens: US2106077A/example-1
- source: US2106077A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.9
- half_field_deg: not given
- wavelength_um: 0.4861
- reading: AI

## Description

A camera lens from the patent "Corrected objective". It has 7 elements with spherical surfaces only.
The focal length is 100 mm at f/1.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the F line (486.1 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 10.09 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.02 | 5.535 | 1.62812 / 60.4 | element 1 |
| 2 | 159.9 | 0.242 | air |  |
| 3 | 38.82 | 6.585 | 1.6178 / 58.7 | element 2 |
| 4 | 162.1 | 6.343 | air |  |
| 5 | 159.9 | 2.929 | 1.59183 / 40.6 | element 3 |
| 6 | 24.9 | 17.09 | air |  |
| 7 | -28.56 | 3.03 | 1.59183 / 40.6 | element 4 |
| 8 | infinity | 1.656 | 1.63585 / 36.7 | element 5 |
| 9 | 61.02 | 7.999 | 1.63108 / 58 | element 6 |
| 10 | -43.1 | 2.444 | air |  |
| 11 | 371.1 | 6.343 | 1.64548 / 56.2 | element 7 |
| 12 | -61.02 | 70.45 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 70.45 | mm | 0.282 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02106077-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.62812 here, 1.62041 there; index of
  surface 3: 1.6178 here, 1.61272 there; index of surface 9: 1.63108 here, 1.62296 there.
- The patent prints the indices for the blue F line only.
