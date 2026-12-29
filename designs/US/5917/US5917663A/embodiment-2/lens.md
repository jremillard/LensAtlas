# Camera lens, 8 elements, 28.61 mm, f/2.89

- lens: US5917663A/embodiment-2
- source: US5917663A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.61
- f_number: 2.89
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide-angle lens with an image stabilizing
function". It has 8 elements with spherical surfaces only. The focal length is 28.61 mm at f/2.89.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.5 | 3.5 | 1.67003 / 47.07 | element 1 |
| 2 | 118.3 | 0.1 | air |  |
| 3 | 36.9 | 1.5 | 1.5168 / 64.1 | element 2 |
| 4 | 15.4 | 4 | air |  |
| 5 | 28.2 | 1.5 | 1.5168 / 64.1 | element 3 |
| 6 | 15.13 | 14.4 | air |  |
| 7 | 28.6 | 4.4 | 1.66755 / 41.96 | element 4 |
| 8 | infinity | 1.35 | air |  |
| 9 | infinity | 4 | 1.62041 / 60.14 | element 5 |
| 10 | -33.97 | 1 | air |  |
| 11 | infinity | 4.3 | air | stop |
| 12 | -20.8 | 2.55 | 1.7552 / 27.61 | element 6 |
| 13 | 53.18 | 1 | air |  |
| 14 | -46.001 | 3.1 | 1.67025 / 57.53 | element 7 |
| 15 | -17.9 | 0.1 | air |  |
| 16 | 109.097 | 3.5 | 1.67025 / 57.53 | element 8 |
| 17 | -34.8 | 38.9793 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.61 | mm | 0.114 | printed | the lens table of Embodiment 2 |
| bf | paraxial focus from the last surface of the table |  | 38.9793 | mm | 0.156 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05917663-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to this height.
