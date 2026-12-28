# Camera lens, 7 elements, 51.6 mm, f/1.4

- lens: US4621909A/embodiment-1
- source: US4621909A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.6
- f_number: 1.4
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Photographic lens of a great aperture ratio".
It has 7 elements with spherical surfaces only. The focal length is 51.6 mm at f/1.4, with a half
field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 8 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.885 | 4.8 | 1.79668 / 45.5 | element 1 |
| 2 | 323.526 | 0.1 | air |  |
| 3 | 27.794 | 5 | 1.79631 / 41 | element 2 |
| 4 | 41.731 | 1.7 | air |  |
| 5 | 86.627 | 1.6 | 1.69895 / 30.1 | element 3 |
| 6 | 18.136 | 15.195 | air |  |
| 7 | -17.038 | 1 | 1.72825 / 28.3 | element 4 |
| 8 | -400 | 7 | 1.79668 / 45.5 | element 5 |
| 9 | -27.275 | 0.2 | air |  |
| 10 | -105.064 | 4.4 | 1.713 / 54 | element 6 |
| 11 | -31.505 | 0.916 | air |  |
| 12 | 125 | 2.8 | 1.77279 / 49.4 | element 7 |
| 13 | -210.375 | 38.1187 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.6 | mm | 0.206 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04621909-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The text of the patent gives the stop as 7.0 in front of surface 7, that is 8.195 behind surface
  6. Use that place.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d6 = 15.195, 16.776; d11 = 0.916, 3.083.
