# Camera lens, 10 elements, 588 mm, f/4.08

- lens: US5745306A/embodiment-3
- source: US5745306A
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 588
- f_number: 4.08
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focusing telephoto lens". It has 10
elements with spherical surfaces only. The focal length is 588 mm at f/4.08.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | 1.5168 / 64.1 |  |
| 2 | infinity | 1.2 | air |  |
| 3 | 247.184 | 18.3 | 1.49782 / 82.52 | element 1 |
| 4 | -702.03 | 0.2 | air |  |
| 5 | 217.555 | 19.8 | 1.49782 / 82.52 | element 2 |
| 6 | -491.808 | 2.5 | air |  |
| 7 | -463.433 | 6.5 | 1.804109 / 46.54 | element 3 |
| 8 | 388.465 | 154.5 | air |  |
| 9 | 104.65 | 5.5 | 1.804109 / 46.54 | element 4 |
| 10 | 68.001 | 14.9 | 1.49782 / 82.52 | element 5 |
| 11 | 7079 | 33.4177 | air |  |
| 12 | 524.96 | 2.8 | 1.787971 / 47.47 | element 6 |
| 13 | 93.816 | 3.4 | air |  |
| 14 | -284.159 | 5.7 | 1.805182 / 25.41 | element 7 |
| 15 | -64.019 | 2.8 | 1.64 / 60.03 | element 8 |
| 16 | 86.558 | 16.5738 | air |  |
| 17 | 112.205 | 7 | 1.518601 / 69.98 | element 9 |
| 18 | -83.713 | 3.5 | 1.80384 / 33.89 | element 10 |
| 19 | -160.774 | 2.7 | air |  |
| 20 | infinity | 36.5 | air | stop |
| 21 | infinity | 2 | air |  |
| 22 | infinity | 2 | 1.5168 / 64.1 |  |
| 23 | infinity | 115.6862 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 588 | mm | 2.35 | printed | the lens table of Embodiment 3 |
| bf | paraxial focus from the last surface of the table |  | 115.6862 | mm | 0.463 | printed | the lens table of Embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05745306-3.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d11 = 33.4177, 44.2811; d16 = 16.5738, 5.7105.
- Field: the plots of the patent are labelled up to this height.
