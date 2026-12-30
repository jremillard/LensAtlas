# Zoom lens, 8 elements, 11.64 mm, f/2.68

- lens: US7855841B2/embodiment-1
- source: US7855841B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.64
- f_number: 2.68
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Reflex, magnifying optical system". It has 8
elements and 6 aspheric surfaces. The focal length is 11.64 mm at f/2.68, with a half field of 14
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11 | 0.5 | 1.9036 / 31.3 | element 1 |
| 2 | 4.48 | 1.75 | air |  |
| 3 | infinity | 4.8 | 1.9036 / 31.3 |  |
| 4 | infinity | 0.383 | air |  |
| 5 | -13.2 | 0.4 | 1.67 / 47.2 | element 2 |
| 6 | 7.28 | 1.35 | 1.9229 / 20.9 | element 3 |
| 7 | 37.5 | 0.5687 | air |  |
| 8 | 4.0675 | 1.6 | 1.5891 / 61.3 | element 4, asphere |
| 9 | -25.543 | 0.44 | air | asphere |
| 10 | 8.24 | 0.4 | 1.9036 / 31.3 | element 5 |
| 11 | 2.84 | 2.11 | 1.5168 / 64.2 | element 6, stop |
| 12 | -8.16 | 4.82663 | air |  |
| 13 | -15.052 | 0.4 | 1.5312 / 56 | element 7, asphere |
| 14 | 3.6637 | 4.87607 | air | asphere |
| 15 | -31.729 | 1.6 | 1.5312 / 56 | element 8, asphere |
| 16 | -4.337 | 2.38 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.000001 | -1.39E-03 | 7.6E-05 | -2.15E-05 | 1.11E-06 |
| 9 | -0.000001 | 1.19E-03 | 1.19E-04 | -2.96E-05 | 2.06E-06 |
| 13 | -0.000001 | -1.18E-02 | 4.7E-03 | -1.72E-03 | 2.56E-04 |
| 14 | -0.000001 | -1.09E-02 | 4.91E-03 | -1.65E-03 | 2.17E-04 |
| 15 | -0.000001 | 3.38E-04 | -1.51E-04 | 2.97E-05 | -6.33E-07 |
| 16 | -0.000001 | 3.24E-03 | -2.7E-04 | 2.19E-05 | 5.09E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.64 | mm | 0.0466 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 2.38 | mm | 0.00952 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: with the numbers of this file the picture is not sharp, also on the axis. A number in
  the patent is probably misprinted. No single change is proven, so nothing was changed.
- A program found the lens in the text of the patent with the help of the Zemax file
  `US07855841-2.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 2.40417). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
