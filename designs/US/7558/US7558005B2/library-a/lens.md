# Miniature camera lens, 4 elements, 4.55 mm, f/2.94

- lens: US7558005B2/library-a
- source: US7558005B2
- example: LensLibrary design 7558005a
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.55
- f_number: 2.94
- half_field_deg: 32.2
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
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | even asphere | 1.4775 | 0.593 | 1.69008 / 53.2 | 0.9663 | stop, asphere |
| 2 | even asphere | 5.0682 | 0.164 | air | 0.9209 | asphere |
| 3 | even asphere | -6.8347 | 0.4 | 1.632 / 23.4 | 0.9104 | asphere |
| 4 | even asphere | 7.8732 | 0.631 | air | 0.8746 | asphere |
| 5 | even asphere | -2.1226 | 0.5 | 1.53318 / 57 | 1.002 | asphere |
| 6 | even asphere | -1.5412 | 0.748 | air | 1.239 | asphere |
| 7 | even asphere | -4.7352 | 0.7 | 1.53318 / 57 | 1.86 | asphere |
| 8 | even asphere | 11.3275 | 0.414 | air | 2.174 | asphere |
| 9 | sphere | infinity | 0.3 | 1.5168 / 64.2 | 2.7 |  |
| 10 | sphere | infinity | 0.45 | air | 2.7 | to the image |
| 11 | sphere | infinity |  |  | 2.856 | image |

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
| 1 | 0.463216 | -1.60433E-02 | 1.09091E-02 | -3.6842E-02 | 1.95185E-02 |
| 2 | 0 | -2.86002E-02 | -1.00935E-03 | -1.18821E-03 | -7.57342E-04 |
| 3 | 0 | 2.50805E-02 | -2.94566E-02 | 9.26425E-02 | -9.25863E-02 |
| 4 | 14.781565 | 1.23512E-01 | 7.66502E-02 | -5.03755E-02 | 1.08034E-01 |
| 5 | 1.095637 | -4.15616E-02 | 2.88804E-03 | 1.71083E-02 | -1.00904E-02 |
| 6 | 0.302832 | 2.46892E-02 | -2.83931E-03 | 2.873E-02 | 7.57955E-05 |
| 7 | 1.427579 | -3.80804E-02 | 1.29103E-02 | -4.06847E-04 | -1.01415E-04 |
| 8 | 0 | -4.99104E-02 | 7.34534E-03 | -1.43693E-03 | 1.12715E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | at 0.546074 um | 4.55 | mm | 0.0182 | printed | text |
| f_1_2 | focal length of surfaces 1-2 in air | at 0.546074 um | 2.82 | mm | 0.0226 | printed | text |
| f_3_4 | focal length of surfaces 3-4 in air | at 0.546074 um | -5.67 | mm | 0.0454 | printed | text |
| f_5_6 | focal length of surfaces 5-6 in air | at 0.546074 um | 8.09 | mm | 0.0647 | printed | text |
| f_7_8 | focal length of surfaces 7-8 in air | at 0.546074 um | -6.14 | mm | 0.0491 | printed | text |
| dist | distortion | image height 2.85 | -0.5 | % | 0.1 | plot | distortion plot |
| zemax_f | focal length, magnitude, in the image medium |  | 4.55419 | mm | 0.00455 | zemax | 7558005a.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 0.456784 | mm | 0.000911 | zemax | 7558005a.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 2.8560295 | mm | 0.0286 | zemax | 7558005a.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/7558005a.zmx` and
  `prescription_files/7558005a.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- The f-number is the printed 2.94. The entrance pupil of 1.54 is from the library and gives 2.96.
- The plate in front of the image is a filter and does not count as an element.
- The patent does not say for which wavelength its focal lengths are. They follow from the table within 0.01 mm
  at 0.546074 um, one of the wavelengths of its plots, for all 15 values of the three examples. At the d
  line they are up to 1% longer. The conditions were changed to 0.546074 um after a first run had shown this.
  The index there follows from the index and Abbe number at the d line.
- A second AI compared the numbers with the source and corrected: number of elements; f-number; wavelength of the printed focal lengths.
