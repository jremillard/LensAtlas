# Miniature camera lens, 4 elements, 4.54 mm, f/2.94

- lens: US7558005B2/library-b
- source: US7558005B2
- example: LensLibrary design 7558005b
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.54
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
| 1 | even asphere | 1.51194 | 0.67 | 1.69008 / 53.2 | 0.9916 | stop, asphere |
| 2 | even asphere | 5.31625 | 0.15 | air | 0.859 | asphere |
| 3 | even asphere | -8.15788 | 0.4 | 1.632 / 23.4 | 0.8345 | asphere |
| 4 | even asphere | 6.88958 | 0.562 | air | 0.8428 | asphere |
| 5 | even asphere | -1.90564 | 0.5 | 1.53318 / 57 | 0.9387 | asphere |
| 6 | even asphere | -1.41409 | 0.748 | air | 1.169 | asphere |
| 7 | even asphere | -4.07088 | 0.7 | 1.53318 / 57 | 1.752 | asphere |
| 8 | even asphere | 13.18805 | 0.41 | air | 2.075 | asphere |
| 9 | sphere | infinity | 0.3 | 1.5168 / 64.2 | 2.7 |  |
| 10 | sphere | infinity | 0.46 | air | 2.7 | to the image |
| 11 | sphere | infinity |  |  | 2.859 | image |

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
| 1 | -0.073251 | 7.73325E-03 | -1.21001E-02 | 3.47984E-02 | -4.66565E-02 |
| 2 | 0 | -3.95068E-02 | -9.46271E-02 | 1.7479E-02 | -1.18394E-01 |
| 3 | 0 | -8.53162E-03 | -1.20389E-01 | 7.8316E-02 | -1.52454E-01 |
| 4 | 29.340662 | 9.80253E-02 | 3.02491E-02 | -1.69318E-02 | 1.09637E-01 |
| 5 | 1.339694 | -2.59577E-02 | 2.2657E-02 | 8.40715E-03 | -1.08247E-02 |
| 6 | 0.142064 | 4.05416E-02 | 4.71296E-03 | 3.27502E-02 | -6.17456E-04 |
| 7 | 0.69957 | -2.6004E-02 | 1.12674E-02 | -5.6903E-04 | -6.43115E-05 |
| 8 | 0 | -5.06441E-02 | 7.33496E-03 | -1.39689E-03 | 1.05734E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | at 0.546074 um | 4.54 | mm | 0.0182 | printed | text |
| f_1_2 | focal length of surfaces 1-2 in air | at 0.546074 um | 2.84 | mm | 0.0227 | printed | text |
| f_3_4 | focal length of surfaces 3-4 in air | at 0.546074 um | -5.79 | mm | 0.0463 | printed | text |
| f_5_6 | focal length of surfaces 5-6 in air | at 0.546074 um | 7.56 | mm | 0.0605 | printed | text |
| f_7_8 | focal length of surfaces 7-8 in air | at 0.546074 um | -5.73 | mm | 0.0458 | printed | text |
| dist | distortion | image height 2.85 | -0.22 | % | 0.1 | plot | distortion plot |
| zemax_f | focal length, magnitude, in the image medium |  | 4.553638 | mm | 0.00455 | zemax | 7558005b.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 0.4675013 | mm | 0.000911 | zemax | 7558005b.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 2.858691 | mm | 0.0286 | zemax | 7558005b.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/7558005b.zmx` and
  `prescription_files/7558005b.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- The f-number is the printed 2.94. The entrance pupil of 1.54 is from the library and gives 2.96.
- The plate in front of the image is a filter and does not count as an element.
- The patent does not say for which wavelength its focal lengths are. They follow from the table within 0.01 mm
  at 0.546074 um, one of the wavelengths of its plots, for all 15 values of the three examples. At the d
  line they are up to 1% longer. The conditions were changed to 0.546074 um after a first run had shown this.
  The index there follows from the index and Abbe number at the d line.
- A second AI compared the numbers with the source and corrected: number of elements; f-number; wavelength of the printed focal lengths.
