# Camera lens, 7 elements, 100 mm, f/1.4

- lens: US4443070A/embodiment-1
- source: US4443070A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Col, Ltd. from the patent "Camera lens system with long back focal distance
and large aperture ratio". It has 7 elements with spherical surfaces only. The focal length is 100
mm at f/1.4, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 15 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.811 | 8.73 | 1.7725 / 49.62 | element 1 |
| 2 | 468.027 | 0.21 | air |  |
| 3 | 48.472 | 9.23 | 1.744 / 44.87 | element 2 |
| 4 | 77.06 | 4.91 | air |  |
| 5 | 104.392 | 3.03 | 1.68893 / 31.16 | element 3 |
| 6 | 32.532 | 29.77 | air |  |
| 7 | -32.861 | 2.04 | 1.7552 / 27.53 | element 4 |
| 8 | 277.302 | 12.84 | 1.8061 / 40.74 | element 5 |
| 9 | -56.417 | 0.21 | air |  |
| 10 | -152.163 | 8.24 | 1.8042 / 46.5 | element 6 |
| 11 | -58.55 | 0.19 | air |  |
| 12 | 290.78 | 6.21 | 1.72 / 50.34 | element 7 |
| 13 | -210.359 | 73.78 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 73.78 | mm | 0.295 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04443070-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The text prints the radius of surface 7 with the other sign. With the sign used here, which is
  that of the Zemax file, the printed focal length follows.
