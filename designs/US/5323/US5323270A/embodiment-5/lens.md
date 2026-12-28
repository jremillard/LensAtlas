# Camera lens, 9 elements, 588 mm, f/4.1

- lens: US5323270A/embodiment-5
- source: US5323270A
- example: Embodiment 5 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 588
- f_number: 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focusing telephoto lens". It has 9
elements with spherical surfaces only. The focal length is 588 mm at f/4.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | 1.5168 / 64.1 |  |
| 2 | infinity | 1.2 | air |  |
| 3 | 201.438 | 18 | 1.49782 / 82.6 | element 1 |
| 4 | -1821.902 | 0.9 | air |  |
| 5 | 201.189 | 19 | 1.49782 / 82.6 | element 2 |
| 6 | -794.165 | 6.6 | air |  |
| 7 | -627.182 | 7 | 1.75692 / 31.7 | element 3 |
| 8 | 551.955 | 103.43 | air |  |
| 9 | 101.17 | 5 | 1.713 / 54 | element 4 |
| 10 | 49.452 | 13 | 1.59319 / 67.9 | element 5 |
| 11 | 145.498 | 7.2137 | air |  |
| 12 | -90000 | 7 | 1.80518 / 25.4 | element 6 |
| 13 | -122.159 | 3.3 | 1.713 / 54 | element 7 |
| 14 | 110.402 | 6.9 | air | stop |
| 15 | -1527.933 | 3.3 | 1.6935 / 53.8 | element 8 |
| 16 | 130.26 | 17.8751 | air |  |
| 17 | 218.27 | 7 | 1.49782 / 82.6 | element 9 |
| 18 | -187.896 | 65.2 | air |  |
| 19 | infinity | 2 | 1.5168 / 64.1 |  |
| 20 | infinity | 135.31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 588 | mm | 2.35 | printed | the lens table of Embodiment 5 |
| bf | paraxial focus from the last surface of the table |  | 135.31 | mm | 0.541 | printed | the lens table of Embodiment 5 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05323270-5.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d11 = 7.2137, 20.4845; d16 = 17.8751, 4.6043.
