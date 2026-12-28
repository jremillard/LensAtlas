# Microscope objective, 8 elements, 2.59713 mm

- lens: US2050024A/library-1
- source: US2050024A
- example: LensLibrary design 2050024
- type: microscope objective
- elements: 8
- surfaces: sphere, ideal lens
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.59713
- numerical_aperture: 0.4 at the object
- object_field_mm: 0.15
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A microscope objective, from the patent "Microscope objective".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- "ideal lens" is a perfect thin lens with the given focal length.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at a distance of 1.2 from surface 1.
- Stop: surface 15.
- Numerical aperture at the object 0.4.
- Fields, object height in mm, in y: 0, 0.1, 0.15.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 2 | 1.52 / 64 | 0.8846 | element I |
| 2 | sphere | -2.513 | 0.1 | air | 1.449 |  |
| 3 | sphere | infinity | 1.6 | 1.52 / 64 | 1.567 | element II |
| 4 | sphere | -4.196 | 0.1 | air | 1.736 |  |
| 5 | sphere | infinity | 0.5 | 1.74 / 28 | 1.726 | element III |
| 6 | sphere | 4.196 | 2.5 | 1.52 / 64 | 1.715 | element IV |
| 7 | sphere | -5.797 | 0.5 | air | 1.806 |  |
| 8 | sphere | 13.15243876 | 2.2 | 1.62 / 64 | 1.72 | element V |
| 9 | sphere | -39.34 | 3.4 | air | 1.494 |  |
| 10 | sphere | -4.01 | 0.5 | 1.74 / 28 | 0.88 | element VI |
| 11 | sphere | 6.619 | 4.5 | air | 0.8996 |  |
| 12 | sphere | -489 | 1.4 | 1.52 / 64 | 1.778 | element VII |
| 13 | sphere | -11.7 | 0 | air | 1.955 |  |
| 14 | sphere | -489 | 1.4 | 1.52 / 64 | 1.975 | element VIII |
| 15 | sphere | -11.7 | 2 | air | 2.079 | stop |
| 16 | ideal lens | infinity | 10 | air | 2.157 | focal length 10 |
| 17 | sphere | infinity |  |  | 0.4566 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| 1.52 / 64 | 1.5256275 | 1.5200016 | 1.5175057 |
| 1.74 / 28 | 1.7587756 | 1.7400051 | 1.7323579 |
| 1.62 / 64 | 1.6267097 | 1.6200019 | 1.6170261 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_f | focal length, magnitude, in the image medium |  | 2.597133 | mm | 0.0026 | zemax | 2050024.txt |
| zemax_mag | paraxial magnification, magnitude |  | 2.119378 |  | 0.00424 | zemax | 2050024.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 0.4566104 | mm | 0.00457 | zemax | 2050024.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/2050024.zmx` and
  `prescription_files/2050024.txt`. They were converted by a script.
- Surface 8 has a radius of 13.152 here and 5.104 in the patent, and lens V an index of 1.62 instead
  of 1.52. Neither gives the focal length of the patent (5.0).
- The focal length of 2.597 includes the ideal lens of the library. The numerical aperture, the object distance and
  the field are also from the library, the patent does not state them.
- A second AI compared the numbers with the source and corrected: number of elements, the ideal lens is not one of the patent.
