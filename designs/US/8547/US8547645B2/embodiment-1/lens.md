# Camera lens, 8 elements, 58.6 mm, f/2.05

- lens: US8547645B2/embodiment-1
- source: US8547645B2
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 58.6
- f_number: 2.05
- half_field_deg: 13.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Lens system". It has 8 elements with
spherical surfaces only. The focal length is 58.6 mm at f/2.05, with a half field of 13.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.415 | 4.78 | 1.7725 / 49.6 | element 1 |
| 2 | 622.841 | 0.1 | air |  |
| 3 | 26.687 | 5 | 1.734 / 51.1 | element 2 |
| 4 | 43.309 | 3.339 | air |  |
| 5 | 87.868 | 2 | 1.69895 / 30.1 | element 3 |
| 6 | 19.416 | 8.3878 | air |  |
| 7 | infinity | 3.75 | air | stop |
| 8 | -21.047 | 1.2 | 1.72825 / 28.3 | element 4 |
| 9 | 39.981 | 7.92 | 1.8061 / 33.3 | element 5 |
| 10 | -31.28 | 0.1 | air |  |
| 11 | infinity | 3 | 1.83481 / 42.7 | element 6 |
| 12 | -62.328 | 1.05 | air |  |
| 13 | infinity | 3.5 | 1.8042 / 46.5 | element 7 |
| 14 | -50.854 | 1.663 | air |  |
| 15 | -44.358 | 1.2 | 1.72825 / 28.3 | element 8 |
| 16 | -126.89 | 33.2895 | air |  |
| 17 | infinity | 3.7 | 1.5168 / 64.2 |  |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 58.6 | mm | 0.234 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08547645-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d6 = 8.3878, 9.8162, 10.0156; d12 = 1.05, 17.2793, 36.5909; d16 = 33.2895, 54.4316,
  77.6372.
