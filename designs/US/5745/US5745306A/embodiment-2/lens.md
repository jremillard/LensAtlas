# Camera lens, 11 elements, 490 mm, f/4.08

- lens: US5745306A/embodiment-2
- source: US5745306A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 490
- f_number: 4.08
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focusing telephoto lens". It has 11
elements with spherical surfaces only. The focal length is 490 mm at f/4.08.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4 | 1.5168 / 64.1 |  |
| 2 | infinity | 1 | air |  |
| 3 | 187.7545 | 15.2 | 1.49782 / 82.52 | element 1 |
| 4 | -1311.4956 | 1.8 | air |  |
| 5 | 212.8668 | 14.2 | 1.49782 / 82.52 | element 2 |
| 6 | -652.4568 | 1.7 | air |  |
| 7 | -612.9315 | 5.9 | 1.80218 / 44.69 | element 3 |
| 8 | 363.4033 | 102.8 | air |  |
| 9 | 103.6178 | 4.9 | 1.65844 / 50.84 | element 4 |
| 10 | 58.022 | 15.3 | 1.49782 / 82.52 | element 5 |
| 11 | 559.6899 | 39.9396 | air |  |
| 12 | -4667.8195 | 3 | 1.772789 / 49.45 | element 6 |
| 13 | 104.0183 | 3.54 | air |  |
| 14 | -158.2754 | 4.8 | 1.84666 / 23.82 | element 7 |
| 15 | -68.336 | 3 | 1.518601 / 69.98 | element 8 |
| 16 | 94.797 | 19.2602 | air |  |
| 17 | infinity | 2 | air | stop |
| 18 | 215.065 | 5.4 | 1.518601 / 69.98 | element 9 |
| 19 | -110.5814 | 1.479 | air |  |
| 20 | -67.4745 | 3.5 | 1.80454 / 39.61 | element 10 |
| 21 | -192.317 | 7.4 | air |  |
| 22 | -5088.9661 | 5.9 | 1.518601 / 69.98 | element 11 |
| 23 | -75.9168 | 40.4 | air |  |
| 24 | infinity | 5 | air |  |
| 25 | infinity | 2 | 1.5168 / 64.1 |  |
| 26 | infinity | 113.7034 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 490 | mm | 1.96 | printed | the lens table of Embodiment 2 |
| bf | paraxial focus from the last surface of the table |  | 113.7034 | mm | 0.455 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05745306-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d11 = 39.9396, 50.7759; d16 = 19.2602, 18.424.
- Field: the plots of the patent are labelled up to this height.
