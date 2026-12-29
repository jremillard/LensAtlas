# Camera lens, 15 elements, 80 mm, f/2.8

- lens: US4468097A/embodiment-2
- source: US4468097A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 80
- f_number: 2.8
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Four-group great aperture ratio zoom lens". It
has 15 elements with spherical surfaces only. The focal length is 80 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 22.928 behind surface 14, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164 | 2.7 | 1.7552 / 27.6 | element 1 |
| 2 | 105.11 | 10.5 | 1.50032 / 82.3 | element 2 |
| 3 | -425.427 | 0.2 | air |  |
| 4 | 160 | 5 | 1.50032 / 82.3 | element 3 |
| 5 | 405.897 | 4.2245 | air |  |
| 6 | -300 | 1.6 | 1.78797 / 47.5 | element 4 |
| 7 | 80.9 | 9 | 1.7552 / 27.6 | element 5 |
| 8 | -66.99 | 1.45 | 1.58144 / 40.8 | element 6 |
| 9 | 90 | 6.6 | air |  |
| 10 | -80 | 1.8 | 1.58913 / 61.2 | element 7 |
| 11 | 346.871 | 50.425 | air |  |
| 12 | 200 | 7 | 1.67025 / 57.6 | element 8 |
| 13 | -65 | 1.45 | 1.80518 / 25.4 | element 9 |
| 14 | -149.342 | 25.318 | air |  |
| 15 | 41.2 | 6 | 1.78797 / 47.5 | element 10 |
| 16 | 158.55 | 6 | air |  |
| 17 | -206.77 | 4.5 | 1.78797 / 47.5 | element 11 |
| 18 | -80.9 | 1.5 | air |  |
| 19 | -78.547 | 2 | 1.7552 / 27.6 | element 12 |
| 20 | 147.06 | 19 | air |  |
| 21 | 260 | 3.5 | 1.63854 / 55.5 | element 13 |
| 22 | -299.3 | 22.7 | air |  |
| 23 | -24.38 | 3 | 1.713 / 54 | element 14 |
| 24 | -48.971 | 0.2 | air |  |
| 25 | 77 | 4.5 | 1.61293 / 37 | element 15 |
| 26 | -295.287 | 40.639 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 80 | mm | 0.32 | printed | the lens table of Embodiment 2 |
| bf | paraxial focus from the last surface of the table |  | 40.639 | mm | 0.163 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004468097_Example02P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d5 = 4.2245, 51.0442, 69.772; d11 = 50.425, 25.6435, 0.8618; d14 = 25.318, 3.280,
  9.334.
- Field: the plots of the patent are labelled up to this angle.
