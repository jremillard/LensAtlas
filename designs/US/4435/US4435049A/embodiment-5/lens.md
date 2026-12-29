# Camera lens, 7 elements, 1 mm, f/2

- lens: US4435049A/embodiment-5
- source: US4435049A
- example: Embodiment 5 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Telephoto lens system". It has 7
elements with spherical surfaces only. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.1414 behind surface 8, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6436 | 0.0744 | 1.617 / 62.8 | element 1 |
| 2 | 3.4873 | 0.0011 | air |  |
| 3 | 0.4708 | 0.0601 | 1.497 / 81.6 | element 2 |
| 4 | 0.9042 | 0.0041 | air |  |
| 5 | 0.3847 | 0.1171 | 1.6425 / 58.4 | element 3 |
| 6 | 0.4385 | 0.0393 | air |  |
| 7 | 0.7168 | 0.0231 | 1.7618 / 26.5 | element 4 |
| 8 | 0.2326 | 0.207 | air |  |
| 9 | -0.3592 | 0.0455 | 1.5814 / 40.8 | element 5 |
| 10 | 0.5959 | 0.075 | 1.72 / 42 | element 6 |
| 11 | -0.538 | 0.006 | air |  |
| 12 | 1.8088 | 0.0582 | 1.6968 / 55.5 | element 7 |
| 13 | -1.097 | 0.4491 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004435049_Example05P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 100 times as large as the lens in the patent.
- Field: the plots of the patent are labelled up to this angle.
