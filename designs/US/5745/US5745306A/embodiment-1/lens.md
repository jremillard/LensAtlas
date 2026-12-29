# Camera lens, 11 elements, 294 mm, f/2.88

- lens: US5745306A/embodiment-1
- source: US5745306A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294
- f_number: 2.88
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focusing telephoto lens". It has 11
elements with spherical surfaces only. The focal length is 294 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4 | 1.5168 / 64.1 |  |
| 2 | infinity | 0.6 | air |  |
| 3 | 173.8655 | 12 | 1.49782 / 82.52 | element 1 |
| 4 | -978.0647 | 0.2 | air |  |
| 5 | 133.6355 | 15 | 1.49782 / 82.52 | element 2 |
| 6 | -464.694 | 5 | 1.804109 / 46.54 | element 3 |
| 7 | 332.9179 | 46.3 | air |  |
| 8 | 99.5535 | 3.5 | 1.744 / 45 | element 4 |
| 9 | 55.631 | 15.9 | 1.49782 / 82.52 | element 5 |
| 10 | -1371.0602 | 29.5505 | air |  |
| 11 | -169.9686 | 2.7 | 1.5168 / 64.1 | element 6 |
| 12 | 67.2847 | 4.51 | air |  |
| 13 | -192.9273 | 7 | 1.80384 / 33.89 | element 7 |
| 14 | -43.081 | 2.8 | 1.58913 / 61.09 | element 8 |
| 15 | 83.8867 | 19.2807 | air |  |
| 16 | infinity | 1.7 | air | stop |
| 17 | 194.0386 | 5.8 | 1.518601 / 69.98 | element 9 |
| 18 | -90.9579 | 3.1 | air |  |
| 19 | -43.5951 | 3.5 | 1.79504 / 28.56 | element 10 |
| 20 | -64.7897 | 7.6 | air |  |
| 21 | -175.8037 | 6.7 | 1.48749 / 70.41 | element 11 |
| 22 | -53.035 | 14.5 | air |  |
| 23 | infinity | 7 | air |  |
| 24 | infinity | 2 | 1.5168 / 64.1 |  |
| 25 | infinity | 84.1335 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 84.1335 | mm | 0.337 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05745306-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d10 = 29.5505, 40.3744; d15 = 19.2807, 8.4568.
- Field: the plots of the patent are labelled up to this height.
