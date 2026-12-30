# Camera lens, 7 elements, 100 mm, f/1.5

- lens: US1975678A/library-1
- source: US1975678A
- example: LensLibrary design 1975678
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.5
- half_field_deg: 21
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A fast photographic lens by Ludwig Bertele, of the Sonnar family, from the patent "Objective".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 7.
- F-number 1.5 (focal length divided by entrance pupil diameter).
- Fields, field angle in deg, in y: 0, 14, 21.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Rays are aimed at the stop. For the values with `zemax_`, the stop radius is 16.6457, the height of the
  real edge ray of the axial beam at surface 7.
- The Zemax file has vignetting factors. The edge rays Py = 1 and -1 then meet the stop at
  VDY + Py (1 - VCY) times the stop radius, and in x at Px (1 - VCX) times that:

| field (deg) | VDY | VCX | VCY |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 14 | 0.1798849 | 0.0134911 | 0.1799039 |
| 21 | 0.3792669 | 0.0679933 | 0.3793056 |

- Image: surface 12, plane, at the paraxial focus. The patent does not give its distance.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 65 | 10.5 | 1.6375 / 56.1 | 34.23 |  |
| 2 | 416.77 | 0.5 | air | 33.61 |  |
| 3 | 37.26 | 11.7 | 1.6727 / 47.3 | 26.74 |  |
| 4 | 104.34 | 7.6 | 1.4675 / 65.7 | 24.81 |  |
| 5 | -247 | 1.9 | 1.689 / 31 | 22.55 |  |
| 6 | 22.14 | 11.95 | air | 17.1 |  |
| 7 | infinity | 1.95 | air | 16.65 | stop |
| 8 | 1904 | 3.4 | 1.5481 / 45.9 | 18.33 |  |
| 9 | 59.85 | 22.4 | 1.6578 / 51.2 | 21.58 |  |
| 10 | -22.06 | 8.4 | 1.5488 / 63 | 21.7 |  |
| 11 | -89.06 | 41.11807499 | air | 26.7 | to the image |
| 12 | infinity |  |  | 36.42 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| 1.6375 / 56.1 | 1.6454151 | 1.6375023 | 1.634056 |
| 1.6727 / 47.3 | 1.6826679 | 1.6727028 | 1.6684517 |
| 1.4675 / 65.7 | 1.4724225 | 1.4675014 | 1.4653096 |
| 1.689 / 31 | 1.7047568 | 1.6890043 | 1.6825401 |
| 1.5481 / 45.9 | 1.5564776 | 1.5481023 | 1.5445412 |
| 1.6578 / 51.2 | 1.6667799 | 1.6578025 | 1.6539374 |
| 1.5488 / 63 | 1.5548378 | 1.5488017 | 1.5461301 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.51 | printed | text |
| zemax_f | focal length, magnitude, in the image medium | with radius 60.61502424 for surface 1 and thickness 34.75113055 for surface 11 | 92.55012 | mm | 0.0926 | zemax | 1975678.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity | with radius 60.61502424 for surface 1 and thickness 34.75113055 for surface 11 | 34.75113 | mm | 0.0348 | zemax | 1975678.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths | with radius 60.61502424 for surface 1 and thickness 34.75113055 for surface 11 | 36.416055 | mm | 0.364 | zemax | 1975678.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/1975678.ZMX` and
  `prescription_files/1975678.txt`. They were converted by a script.
- Surface 1 has a radius of 65.0 in the patent and 60.61502424 in the Zemax file. The table has the
  value of the patent. The values with `zemax_` belong to the lens of the Zemax file, so they need the
  two numbers in their conditions. Its focal length also sets the entrance pupil for them.
- With 65.0 the focal length is 97.0, but the patent says 100. Its numbers do not agree with each other.
- The patent gives the place of the stop only in FIG. 1. 11.95 and 1.95 add up to its 13.9.
- A second AI compared the numbers with the source and corrected: radius of surface 1, the distance to the image, the vignetting of
  the Zemax file, which was missing, and the size of the stop that the rays fill.
- **Doubtful value** `f` (calculated 96.96): the reason is given in the notes above.
