# Microscope objective, 16 elements, 4.89 mm

- lens: US5982559A/example-1
- source: US5982559A
- example: Example 1 in text.md
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.89
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Nikon Corporation from the patent "Immersion microscope objective lens
system". It has 16 elements with spherical surfaces only. The focal length is 4.89 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 10. The lens table prints only the whole space. The Zemax file has the
  stop 2.919 behind surface 10.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.65 | 1.52 / 58.9 | element 1 |
| 2 | -1.0508 | 3.35 | 1.77 / 50.22 | element 2 |
| 3 | -3.5214 | 0.1 | air |  |
| 4 | -9.9147 | 3.35 | 1.5 / 82.52 | element 3 |
| 5 | -6.1507 | 0.1 | air |  |
| 6 | -47.078 | 3.4 | 1.5 / 82.52 | element 4 |
| 7 | -12.0508 | 0.1 | air |  |
| 8 | -30.77 | 1.1 | 1.55 / 45.87 | element 5 |
| 9 | 22.1996 | 7.3 | 1.43 / 95.25 | element 6 |
| 10 | -13.3198 | 0.1 | air |  |
| 11 | 68.852 | 1.3 | 1.61 / 44.41 | element 7 |
| 12 | 15.0998 | 7.05 | 1.43 / 92.25 | element 8 |
| 13 | -20.3123 | 0.05 | air |  |
| 14 | 17.3355 | 1.85 | 1.71 / 53.93 | element 9 |
| 15 | 9.5626 | 6.45 | 1.43 / 95.25 | element 10 |
| 16 | -43.693 | 1.1 | 1.5 / 56.41 | element 11 |
| 17 | 25.286 | 0.1 | air |  |
| 18 | 9.5077 | 4.85 | 1.5 / 82.52 | element 12 |
| 19 | 1999.5 | 7.1 | 1.53 / 51.35 | element 13 |
| 20 | 5.2034 | 3.05 | air |  |
| 21 | -5.4879 | 6.1 | 1.77 / 50.22 | element 14 |
| 22 | -128.035 | 3.75 | 1.55 / 45.87 | element 15 |
| 23 | -12.0994 | 0.1 | air |  |
| 24 | -20.7999 | 1.7 | 1.58 / 40.76 | element 16 |
| 25 | -12.0994 | -37.4092 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.89 | mm | 0.0196 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US05982559-1.zmx` from the page
  [microscopes](https://www.lens-designs.com/microscopes) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.52 here, 1.51823 there; index of
  surface 4: 1.5 here, 1.49782 there; index of surface 6: 1.5 here, 1.49782 there; index of surface
  8: 1.55 here, 1.54814 or 1.54814 there; index of surface 9: 1.43 here, 1.43385 there; index of
  surface 11: 1.61 here, 1.61266 there; index of surface 12: 1.43 here, 1.43385 there; index of
  surface 14: 1.71 here, 1.713 there; index of surface 15: 1.43 here, 1.43385 there; index of
  surface 18: 1.5 here, 1.49782 there; index of surface 22: 1.55 here, 1.54814 or 1.54814 there.
