# Camera lens, 11 elements, 392 mm, f/2.88

- lens: US6239919B1/embodiment-4
- source: US6239919B1
- example: Embodiment 4 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392
- f_number: 2.88
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focusing telephoto lens having high
speed aperture ratio". It has 11 elements with spherical surfaces only. The focal length is 392 mm
at f/2.88.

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
| 1 | infinity | 5 | 1.5168 / 64.1 |  |
| 2 | infinity | 1 | air |  |
| 3 | 187.1041 | 20.1 | 1.49782 / 82.52 | element 1 |
| 4 | -746.4748 | 0.6 | air |  |
| 5 | 200.0582 | 20.1 | 1.49782 / 82.52 | element 2 |
| 6 | -396.5666 | 2.1 | air |  |
| 7 | -372.8865 | 7 | 1.787971 / 47.47 | element 3 |
| 8 | 357.8219 | 106.4 | air |  |
| 9 | 78.174 | 4.6 | 1.796681 / 45.37 | element 4 |
| 10 | 52.62 | 17 | 1.49782 / 82.52 | element 5 |
| 11 | 699.21 | 24.59533 | air |  |
| 12 | -490.708 | 2.5 | 1.80384 / 33.89 | element 6 |
| 13 | 67.859 | 4.45 | air |  |
| 14 | -227.924 | 6.7 | 1.805182 / 25.41 | element 7 |
| 15 | -45.153 | 2.3 | 1.64 / 60.03 | element 8 |
| 16 | 155.456 | 27.44354 | air |  |
| 17 | infinity | 1.3 | air | stop |
| 18 | 263.755 | 4.6 | 1.6968 / 55.6 | element 9 |
| 19 | -128.703 | 2.24 | air |  |
| 20 | -58.397 | 2.9 | 1.80384 / 33.89 | element 10 |
| 21 | -172.863 | 0.6 | air |  |
| 22 | 46400 | 5.5 | 1.64 / 60.03 | element 11 |
| 23 | -66.68 | 22 | air |  |
| 24 | infinity | 7.2 | air |  |
| 25 | infinity | 2 | 1.5168 / 64.1 |  |
| 26 | infinity | 83.53862 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392 | mm | 1.57 | printed | the lens table of Embodiment 4 |
| bf | paraxial focus from the last surface of the table |  | 83.53862 | mm | 0.334 | printed | the lens table of Embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US006239919_Example04P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 22: inf here, 46400 there.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d11 = 24.59533, 35.45378; d16 = 27.44354, 16.58509.
- Field: the plots of the patent are labelled up to this height.
