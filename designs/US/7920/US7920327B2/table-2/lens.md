# Camera lens, 7 elements, 5.52 mm, f/2.81

- lens: US7920327B2/table-2
- source: US7920327B2
- example: Table 2 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.52
- f_number: 2.81
- half_field_deg: 30.11
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Sony Corporation from the patent "Image capturing apparatus and optical adjustment
method". It has 7 elements and 5 aspheric surfaces. The focal length is 5.52 mm at f/2.81, with a
half field of 30.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 218.5859 | 0.7 | 1.883 / 40.8 | element 1 |
| 2 | 8.2896 | 0.2 | 1.5342 / 41.7 | element 2 |
| 3 | 6.6458 | 2.1 | air | asphere |
| 4 | 12.4028 | 1.8 | 1.92286 / 20.9 | element 3 |
| 5 | 34.087 | 18.85 | air |  |
| 6 | infinity | 0 | air | stop |
| 7 | 5.3761 | 1.632 | 1.6935 / 53.3 | element 4, asphere |
| 8 | -50.4856 | 0.1 | air | asphere |
| 9 | 10.6666 | 1.421 | 1.83481 / 42.7 | element 5 |
| 10 | -15.4769 | 0.403 | 1.72825 / 28.3 | element 6 |
| 11 | 3.669 | 0 | air |  |
| 12 | infinity | 5.056 | air |  |
| 13 | 27.0918 | 1.894 | 1.5247 / 56.2 | element 7, asphere |
| 14 | -12.3513 | 2.635 | air | asphere |
| 15 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 16 | infinity | 1 | air |  |
| 17 | infinity | 0.5 | 1.618 / 63.4 |  |
| 18 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -5.032116E-04 | -1.566169E-06 | -6.296946E-08 | -4.131763E-09 |
| 7 | 0 | -5.642369E-04 | 2.840627E-05 | -6.556837E-06 | 6.224282E-07 |
| 8 | 0 | 3.884155E-04 | 3.594826E-05 | -6.570794E-06 | 7.852812E-07 |
| 13 | 0 | 8.177874E-04 | -1.724223E-04 | 9.685148E-06 | -2.412672E-07 |
| 14 | 0 | 1.718332E-03 | -2.303302E-04 | 1.18136E-05 | -2.591639E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.52 | mm | 0.0221 | printed | the lens table of Table 2 |
| bf | paraxial focus from the last surface of the table |  | 0.6 | mm | 0.051 | printed | the lens table of Table 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US07920327-1.ZMX` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 5.4696. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- The Zemax file differs from the patent: thickness of surface 12: 2.635 here, 2.76189 there;
  thickness of surface 14: 1 here, 0.15 there; thickness of surface 15: 0.5 here, 0.85 there; index
  of surface 15: 1.618 here, 1.62014 there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 5.4696). A number in
  the table or the printed value may be misprinted, or it is rounded differently.
