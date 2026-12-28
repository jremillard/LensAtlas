# Camera lens, 7 elements, 51.61 mm, f/1.2

- lens: US4621909A/embodiment-3
- source: US4621909A
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.61
- f_number: 1.2
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Photographic lens of a great aperture ratio".
It has 7 elements with spherical surfaces only. The focal length is 51.61 mm at f/1.2, with a half
field of 23.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 9.9 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.07 | 5.3 | 1.79668 / 45.5 | element 1 |
| 2 | 184.282 | 0.6 | air |  |
| 3 | 29.92 | 7.15 | 1.79631 / 41 | element 2 |
| 4 | 50.5 | 2 | air |  |
| 5 | 60.5 | 1 | 1.71736 / 29.5 | element 3 |
| 6 | 17.728 | 17.6 | air |  |
| 7 | -17.5 | 1.3 | 1.7552 / 27.6 | element 4 |
| 8 | 1000 | 8.45 | 1.77279 / 49.4 | element 5 |
| 9 | -28 | 0.1 | air |  |
| 10 | -142 | 6.8 | 1.77279 / 49.4 | element 6 |
| 11 | -35.94 | 0.516 | air |  |
| 12 | 92 | 3.3 | 1.7443 / 49.5 | element 7 |
| 13 | -277.852 | 38.049 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.61 | mm | 0.206 | printed | the lens table of Embodiment 3 |
| bf | paraxial focus from the last surface of the table |  | 38.049 | mm | 0.152 | printed | the lens table of Embodiment 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004621909_Example03_Tale16.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The text of the patent gives the stop as 8.7 in front of surface 7. Use that place.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d6 = 17.6, 18.251; d11 = 0.516, 2.003.
