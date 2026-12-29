# Camera lens, 10 elements, 294 mm, f/4.08

- lens: US5757555A/embodiment-1
- source: US5757555A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294
- f_number: 4.08
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focusing type telephoto lens". It has
10 elements with spherical surfaces only. The focal length is 294 mm at f/4.08.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.6704 | 4 | 1.79631 / 40.9 | element 1 |
| 2 | 77.3892 | 11 | 1.49782 / 82.52 | element 2 |
| 3 | 865.8373 | 65.6 | air |  |
| 4 | 54.8552 | 2.9 | 1.79631 / 40.9 | element 3 |
| 5 | 37.743 | 12.7 | 1.49782 / 82.52 | element 4 |
| 6 | 759.906 | 29.37081 | air |  |
| 7 | -126.4606 | 2 | 1.796681 / 45.37 | element 5 |
| 8 | 85.4096 | 2 | air |  |
| 9 | 6541.5971 | 6 | 1.80384 / 33.89 | element 6 |
| 10 | -31.9679 | 2 | 1.64 / 60.03 | element 7 |
| 11 | 63.7048 | 12.24393 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 333.3759 | 4.5 | 1.48749 / 70.41 | element 8 |
| 14 | -103.058 | 3 | air |  |
| 15 | -33.1342 | 3 | 1.79504 / 28.56 | element 9 |
| 16 | -45.906 | 2.9 | air |  |
| 17 | -171.2558 | 5 | 1.48749 / 70.41 | element 10 |
| 18 | -42.4103 | 113.37196 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 113.37196 | mm | 0.453 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05757555-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d6 = 29.37081, 36.64968; d11 = 12.24393, 4.96507.
- Field: the plots of the patent are labelled up to this height.
