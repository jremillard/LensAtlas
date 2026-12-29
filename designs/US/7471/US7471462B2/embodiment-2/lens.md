# Zoom lens, 12 elements, 56.9 mm, f/4.16

- lens: US7471462B2/embodiment-2
- source: US7471462B2
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.9
- f_number: 4.16
- half_field_deg: 13.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements with spherical surfaces only. The focal length is 56.9 mm at f/4.16.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.99515 | 4.75045 | 1.51633 / 64.14 | element 1 |
| 2 | -808.56 | 0.15 | air |  |
| 3 | 77.54341 | 2.6 | 1.801 / 34.97 | element 2 |
| 4 | 41.96489 | 5.6768 | 1.497 / 81.54 | element 3 |
| 5 | 338.8565 | 7.19326 | air |  |
| 6 | -209.128 | 1.4 | 1.713 / 53.87 | element 4 |
| 7 | 19.23569 | 3.20257 | 1.84666 / 23.93 | element 5 |
| 8 | 44.55107 | 2.32179 | air |  |
| 9 | -43.5451 | 1.1 | 1.804 / 46.57 | element 6 |
| 10 | 278.5068 | 31.47406 | air |  |
| 11 | 52.26289 | 2.99623 | 1.63854 / 55.38 | element 7 |
| 12 | -95.0852 | 0.15 | air |  |
| 13 | 47.03856 | 2.89978 | 1.60311 / 60.64 | element 8 |
| 14 | -231.037 | 1.56909 | air |  |
| 15 | infinity | 0.49801 | air | stop |
| 16 | 30.2435 | 2.78922 | 1.48749 / 70.23 | element 9 |
| 17 | 226.3014 | 0.60067 | air |  |
| 18 | -125.291 | 3.02154 | 1.84666 / 23.78 | element 10 |
| 19 | 49.05197 | 11.42731 | air |  |
| 20 | 65.37414 | 2.01377 | 1.834 / 37.16 | element 11 |
| 21 | 23.64292 | 8.70092 | air |  |
| 22 | 47.7313 | 2.36466 | 1.68893 / 31.07 | element 12 |
| 23 | -173.907 | 52.4531 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.9 | mm | 0.228 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US007471462_Example02P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
- Field: the plots of the patent are labelled up to this angle.
