# Zoom lens, 8 elements, 18.5 to 53.5 mm, f/3.56 to 5.9

- lens: US20060007559A1/example-4
- source: US20060007559A1
- example: Example 4 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.5
- f_number: 3.56 to 5.9
- half_field_deg: 38.9 to 14.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 8 elements and one
aspheric surface. The focal length is 18.5 to 53.5 mm at f/3.56 to 5.9, with a half field of 38.9 to
14.93 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 |
|---|---|---|---|---|---|
| 1 | 18.5 | 3.56 | 38.9 | 44.09357 | 41.8429 |
| 2 | 35 | 4.65 | 22.3 | 13.18951 | 62.0096 |
| 3 | 53.5 | 5.9 | 14.93 | 1.20774 | 84.6208 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 181.0591 | 2 | 1.7725 / 49.61 | element 1 |
| 2 | 17.2 | 0.2 | 1.55389 / 38.09 | element 2 |
| 3 | 12.763 | 12.25 | air | asphere |
| 4 | 33.8814 | 2.8 | 1.86074 / 23.06 | element 3 |
| 5 | 65.8125 | d5 | air |  |
| 6 | 42.5378 | 2.6 | 1.497 / 81.61 | element 4 |
| 7 | -94.5446 | 1.8 | air |  |
| 8 | infinity | 2 | air | stop |
| 9 | 24.2385 | 4 | 1.5168 / 64.1 | element 5 |
| 10 | -35.8523 | 0.8 | 1.7725 / 49.61 | element 6 |
| 11 | 67.243 | 11.2 | air |  |
| 12 | 54.1555 | 0.8 | 1.834 / 37.17 | element 7 |
| 13 | 15.5723 | 4.5 | 1.5168 / 64.1 | element 8 |
| 14 | -35.4635 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 3 | -0.9625 | 7.9879E-06 | 3.0368E-06 | -2.1516E-08 | 5.2594E-11 | -2.5891E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | the lens table of Example 4 |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | the lens table of Example 4 |
| f_3 | focal length | position 3 | 53.5 | mm | 0.214 | printed | the lens table of Example 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20060007559_Example04P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to these angles.
- Aperture: the plots of the patent are labelled with these F-numbers.
