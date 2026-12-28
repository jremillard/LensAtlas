# Camera lens, 8 elements, 392 mm, f/3.6

- lens: US5323270A/embodiment-1
- source: US5323270A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focusing telephoto lens". It has 8
elements with spherical surfaces only. The focal length is 392 mm at f/3.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 198.577 | 13 | 1.49782 / 82.6 | element 1 |
| 2 | -550.482 | 1 | air |  |
| 3 | 131.746 | 16.6 | 1.49782 / 82.6 | element 2 |
| 4 | -1037.798 | 7.56 | air |  |
| 5 | -555.893 | 5.2 | 1.75692 / 31.6 | element 3 |
| 6 | 304.686 | 41.13 | air |  |
| 7 | 245.724 | 3.5 | 1.49782 / 82.6 | element 4 |
| 8 | 551.583 | 37.3781 | air |  |
| 9 | -1528.622 | 5.7 | 1.6727 / 32.2 | element 5, stop |
| 10 | -100.624 | 2.5 | 1.5168 / 64.1 | element 6 |
| 11 | 130.475 | 3.85 | air |  |
| 12 | -200.681 | 2.5 | 1.56384 / 60.7 | element 7 |
| 13 | 81.646 | 18.41 | air |  |
| 14 | 378.614 | 5.7 | 1.49782 / 82.6 | element 8 |
| 15 | -97.258 | 56.5 | air |  |
| 16 | infinity | 2 | 1.5168 / 64.1 |  |
| 17 | infinity | 96.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392 | mm | 1.57 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 96.5 | mm | 0.386 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05323270-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d8 = 37.3781, 50.3535.
