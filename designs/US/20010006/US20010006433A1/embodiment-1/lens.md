# Zoom lens, 11 elements, 103 mm, f/4.8

- lens: US20010006433A1/embodiment-1
- source: US20010006433A1
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 103
- f_number: 4.8
- half_field_deg: 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by ASAHI KOGAKU KOGYO KABUSHIKI KAISHA from the patent "Zoom lens system". It has 11
elements with spherical surfaces only. The focal length is 103 mm at f/4.8, with a half field of
11.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.86 | 5.672 | 1.48749 / 70.2 | element 1 |
| 2 | -310.301 | 0.15 | air |  |
| 3 | 83.006 | 1.9 | 1.80518 / 25.4 | element 2 |
| 4 | 56.948 | 0.184 | air |  |
| 5 | 57.774 | 6.301 | 1.48749 / 70.2 | element 3 |
| 6 | 219.852 | 14.662 | air |  |
| 7 | 547.113 | 1.4 | 1.744 / 44.8 | element 4 |
| 8 | 18.043 | 5.271 | 1.80518 / 25.4 | element 5 |
| 9 | 57.829 | 2.684 | air |  |
| 10 | -53.299 | 1.3 | 1.804 / 46.6 | element 6 |
| 11 | 141.758 | 21.956 | air |  |
| 12 | infinity | 0.75 | air | stop |
| 13 | 75.674 | 3.777 | 1.6516 / 58.5 | element 7 |
| 14 | -75.674 | 0.1 | air |  |
| 15 | 35.935 | 5.354 | 1.51633 / 64.1 | element 8 |
| 16 | -55.726 | 1.3 | 1.84666 / 23.8 | element 9 |
| 17 | 541.889 | 42.454 | air |  |
| 18 | 65.681 | 2.564 | 1.80518 / 25.4 | element 10 |
| 19 | -374.379 | 3.329 | air |  |
| 20 | -31.064 | 1.2 | 1.804 / 46.6 | element 11 |
| 21 | -277.927 | 49.7104 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 103 | mm | 0.412 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20010006433_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
