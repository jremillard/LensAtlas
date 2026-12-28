# Telephoto lens, 17 elements, 600 mm, f/5.6

- lens: US4848883A/example-4
- source: US4848883A
- example: Example 4 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 600
- f_number: 5.6
- half_field_deg: 2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto zoom lens system
having four lens groups". It has 17 elements with spherical surfaces only. The focal length is 600
mm at f/5.6, with a half field of 2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 26. The lens table prints only the whole space. The Zemax file has the
  stop 7 behind surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.892 | 14 | 1.48749 / 70.2 | element 1 |
| 2 | 889.737 | 0.5 | air |  |
| 3 | 321.865 | 5.6 | 1.68893 / 31.1 | element 2 |
| 4 | 155.622 | 2.4 | air |  |
| 5 | 137.792 | 13.1 | 1.497 / 81.6 | element 3 |
| 6 | 2243.061 | 67.9 | air |  |
| 7 | -282.635 | 4.2 | 1.7725 / 49.6 | element 4 |
| 8 | 140.358 | 3.5 | air |  |
| 9 | 216.567 | 8 | 1.68893 / 31.1 | element 5 |
| 10 | -1022.29 | 34.78 | air |  |
| 11 | -493.685 | 6.8 | 1.497 / 81.6 | element 6 |
| 12 | -152.657 | 0.1 | air |  |
| 13 | 96.269 | 9.7 | 1.497 / 81.6 | element 7 |
| 14 | 3071.999 | 2.1 | air |  |
| 15 | -340.351 | 3.6 | 1.68893 / 31.1 | element 8 |
| 16 | 3882.868 | 39.95 | air |  |
| 17 | -5180.327 | 5.4 | 1.80518 / 25.4 | element 9 |
| 18 | -64.294 | 2.3 | 1.6968 / 55.5 | element 10 |
| 19 | 74.441 | 4.8 | air |  |
| 20 | -67.581 | 2.1 | 1.72916 / 54.7 | element 11 |
| 21 | 6659.197 | 0.98 | air |  |
| 22 | 155.984 | 8.2 | 1.48749 / 70.2 | element 12 |
| 23 | -46.078 | 2.4 | 1.68893 / 31.1 | element 13 |
| 24 | -89.421 | 29.13 | air |  |
| 25 | 66.696 | 4.7 | 1.497 / 81.6 | element 14 |
| 26 | 167.342 | 85.92 | air |  |
| 27 | 78.159 | 4.8 | 1.61484 / 51.2 | element 15 |
| 28 | -191.355 | 8 | air |  |
| 29 | -62.59 | 1.8 | 1.79952 / 42.2 | element 16 |
| 30 | 63.565 | 0.3 | air |  |
| 31 | 55.289 | 5 | 1.62588 / 35.7 | element 17 |
| 32 | 2697.022 | 87.2975 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 600 | mm | 2.4 | printed | the lens table of Example 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004848883_Example04P.zmx` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
