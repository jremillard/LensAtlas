# Zoom lens, 15 elements, 80 mm, f/4.5

- lens: US3615125A/example-1
- source: US3615125A
- example: Example 1, page 4 of the PDF
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 80
- f_number: 4.5
- half_field_deg: 15.11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens from the patent "COMPACT TELEPHOTO TYPE ZOOM LENS". It has 15 elements with spherical
surfaces only. The focal length is 80 mm at f/4.5, with a half field of 15.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 18. The lens table prints only the whole space. The Zemax file has the
  stop 3 behind surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.951 | 5 | 1.62041 / 60.3 | element 1 |
| 2 | -381.17 | 0.1 | air |  |
| 3 | 135.63 | 7.3 | 1.61375 / 56.3 | element 2 |
| 4 | -156 | 2 | 1.7552 / 27.5 | element 3 |
| 5 | 357.629 | 1.33 | air |  |
| 6 | 10000 | 3.7 | 1.68893 / 31.1 | element 4 |
| 7 | -44.55 | 1 | 1.51728 / 69.6 | element 5 |
| 8 | 49.824 | 4.4 | air |  |
| 9 | -45.25 | 1.2 | 1.62041 / 60.3 | element 6 |
| 10 | 149.585 | 39.4 | air |  |
| 11 | 121.5 | 4 | 1.62041 / 60.3 | element 7 |
| 12 | -51.315 | 1 | 1.62004 / 36.3 | element 8 |
| 13 | -148.009 | 10.88 | air |  |
| 14 | 80.803 | 4.7 | 1.54814 / 45.9 | element 9 |
| 15 | -1347.294 | 0.7 | air |  |
| 16 | 32.6 | 10.4 | 1.53172 / 48.9 | element 10 |
| 17 | -222.2 | 2.8 | 1.7847 / 26.1 | element 11 |
| 18 | 44.818 | 38.1 | air |  |
| 19 | 103.461 | 3.8 | 1.5168 / 64.2 | element 12 |
| 20 | -63.36 | 3 | air |  |
| 21 | -31.22 | 1.5 | 1.744 / 44.9 | element 13 |
| 22 | 40 | 4.9 | 1.69895 / 30 | element 14 |
| 23 | infinity | 0.1 | air |  |
| 24 | 62.328 | 4 | 1.70154 / 41.1 | element 15 |
| 25 | -2085.243 | 40 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 80 | mm | 0.32 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 40 | mm | 0.16 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003615125_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
