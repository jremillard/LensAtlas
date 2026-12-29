# Camera lens, 6 elements, 100 mm

- lens: US4390250A/embodiment-1
- source: US4390250A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 6
elements with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.28 behind surface 6, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.354 | 8.48 | 1.7725 / 49.66 | element 1 |
| 2 | 72.216 | 3.81 | air |  |
| 3 | -219.771 | 2.93 | 1.84666 / 23.9 | element 2 |
| 4 | 88.278 | 5.81 | air |  |
| 5 | 62.729 | 5.87 | 1.72 / 43.7 | element 3 |
| 6 | -159.925 | 6.57 | air |  |
| 7 | -154.973 | 5.87 | 1.74 / 28.29 | element 4 |
| 8 | -208.075 | 11.53 | air |  |
| 9 | -19.275 | 3.52 | 1.68893 / 31.08 | element 5 |
| 10 | -40.914 | 2.85 | air |  |
| 11 | -156.17 | 10.27 | 1.80518 / 25.43 | element 6 |
| 12 | -70.171 | 33.9384 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04390250-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file is 0.333 times as large as the lens in the patent.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
