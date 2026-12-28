# Miniature camera lens, 4 elements, 4.57 mm, f/2.94

- lens: US7558005B2/library-c
- source: US7558005B2
- example: LensLibrary design 7558005c
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.57
- f_number: 2.94
- half_field_deg: 32.1
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A lens for a mobile phone, with plastic aspheres, from the patent "Compact lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 1.54.
- Fields, field angle in deg, in y: 0, 22, 32.2.
- Vignetting factors as in Zemax (a ray at Py of the pupil goes through VDY + Py (1 - VCY), one at Px
  through Px (1 - VCX)), used only for `zemax_ih`: at 32.2 deg VDY -0.182537, VCX 0.00311215, VCY 0.182554.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | even asphere | 1.50432 | 0.67 | 1.69008 / 53.2 | 0.8845 | stop, asphere |
| 2 | even asphere | 5.066 | 0.142 | air | 0.8566 | asphere |
| 3 | even asphere | -9.31311 | 0.4 | 1.632 / 23.4 | 0.8192 | asphere |
| 4 | even asphere | 6.60083 | 0.569 | air | 0.7721 | asphere |
| 5 | even asphere | -1.88655 | 0.496 | 1.53318 / 57 | 0.9294 | asphere |
| 6 | even asphere | -1.41742 | 0.753 | air | 1.189 | asphere |
| 7 | even asphere | -3.92321 | 0.7 | 1.53318 / 57 | 1.9 | asphere |
| 8 | even asphere | 14.3304 | 0.42 | air | 2.2 | asphere |
| 9 | sphere | infinity | 0.3 | 1.5168 / 64.2 | 2.75 |  |
| 10 | sphere | infinity | 0.45 | air | 2.75 | to the image |
| 11 | sphere | infinity |  |  | 2.862 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| 1.69008 / 53.2 | 1.6991335 | 1.6900826 | 1.6861673 |
| 1.632 / 23.4 | 1.6512491 | 1.6320052 | 1.6242517 |
| 1.53318 / 57 | 1.5396912 | 1.5331819 | 1.5303409 |
| 1.5168 / 64.2 | 1.5223747 | 1.5168016 | 1.514328 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.07531 | 7.58325E-03 | -1.22299E-02 | 3.49701E-02 | -4.58337E-02 |
| 2 | 0 | -4.05709E-02 | -9.69446E-02 | 1.61929E-02 | -1.16837E-01 |
| 3 | 0 | -9.07281E-03 | -1.20741E-01 | 8.01632E-02 | -1.54025E-01 |
| 4 | 29.18577 | 9.77258E-02 | 3.08518E-02 | -1.32978E-02 | 1.12021E-01 |
| 5 | 1.323874 | -2.3112E-02 | 2.33887E-02 | 7.69382E-03 | -1.11013E-02 |
| 6 | 0.144271 | 4.25056E-02 | 6.18286E-03 | 3.23716E-02 | -1.21572E-03 |
| 7 | 0.628952 | -2.4893E-02 | 1.13065E-02 | -5.71092E-04 | -6.60843E-05 |
| 8 | 0 | -5.10307E-02 | 7.39725E-03 | -1.39838E-03 | 1.05302E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | at 0.546074 um | 4.57 | mm | 0.0183 | printed | text |
| f_1_2 | focal length of surfaces 1-2 in air | at 0.546074 um | 2.87 | mm | 0.023 | printed | text |
| f_3_4 | focal length of surfaces 3-4 in air | at 0.546074 um | -5.99 | mm | 0.0479 | printed | text |
| f_5_6 | focal length of surfaces 5-6 in air | at 0.546074 um | 7.78 | mm | 0.0622 | printed | text |
| f_7_8 | focal length of surfaces 7-8 in air | at 0.546074 um | -5.68 | mm | 0.0454 | printed | text |
| dist | distortion | image height 2.85 | -0.65 | % | 0.1 | plot | distortion plot |
| zemax_f | focal length, magnitude, in the image medium |  | 4.580477 | mm | 0.00458 | zemax | 7558005c.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 0.4591014 | mm | 0.000916 | zemax | 7558005c.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 2.8622705 | mm | 0.0286 | zemax | 7558005c.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/7558005c.zmx` and
  `prescription_files/7558005c.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- The f-number is the printed 2.94. The entrance pupil of 1.54 is from the library and gives 2.97.
- The plate in front of the image is a filter and does not count as an element.
- The printed half field is 32.1 degrees. The library uses 32.2, which stays in the list of fields because the
  Zemax value of the ray height needs it.
- The patent does not say for which wavelength its focal lengths are. They follow from the table within 0.01 mm
  at 0.546074 um, one of the wavelengths of its plots, for all 15 values of the three examples. At the d
  line they are up to 1% longer. The conditions were changed to 0.546074 um after a first run had shown this.
  The index there follows from the index and Abbe number at the d line.
- A second AI compared the numbers with the source and corrected: number of elements; f-number; wavelength of the printed focal lengths; half field in the header.
