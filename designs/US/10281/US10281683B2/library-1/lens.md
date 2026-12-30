# Miniature camera lens, 6 elements, 4.51 mm, f/1.68

- lens: US10281683B2/library-1
- source: US10281683B2
- example: LensLibrary design 10281683
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.51
- f_number: 1.68
- half_field_deg: 40.5
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A lens for a mobile phone, with plastic aspheres, from the patent "Imaging lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- Semi-diameters are those of the Zemax file, for its smaller field of 20 degrees and entrance pupil of 2.75. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter 2.68.
- Fields, field angle in deg, in y: 0, 20.25, 40.5.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 1 | air | 1.912 |  |
| 2 | sphere | infinity | 0.4759 | air | 1.548 |  |
| 3 | sphere | infinity | -0.4759 | air | 1.375 | stop |
| 4 | even asphere | 2.2807 | 0.7023 | 1.545 / 56 | 1.377 | asphere |
| 5 | even asphere | 6.4502 | 0.4002 | air | 1.319 | asphere |
| 6 | even asphere | 3.4806 | 0.27 | 1.661 / 20.4 | 1.254 | asphere |
| 7 | even asphere | 2.4649 | 0.1633 | air | 1.256 | asphere |
| 8 | even asphere | 35.5203 | 0.6987 | 1.545 / 56 | 1.257 | asphere |
| 9 | even asphere | -4.2925 | 0.5979 | air | 1.261 | asphere |
| 10 | even asphere | -2.0342 | 0.36 | 1.661 / 20.4 | 1.169 | asphere |
| 11 | even asphere | -2.9113 | 0.05 | air | 1.195 | asphere |
| 12 | even asphere | 2.1215 | 0.6038 | 1.545 / 56 | 1.099 | asphere |
| 13 | even asphere | 3.9866 | 0.6618 | air | 0.9947 | asphere |
| 14 | even asphere | 4.7486 | 0.5109 | 1.545 / 56 | 1.337 | asphere |
| 15 | even asphere | 1.7799 | 0.2311 | air | 1.429 | asphere |
| 16 | sphere | infinity | 0.2 | 1.517 / 64.2 | 1.437 |  |
| 17 | sphere | infinity | 0.55 | air | 1.456 | to the image |
| 18 | sphere | infinity |  |  | 1.757 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 1.400407E-04 | -2.874932E-03 | 8.591565E-03 | -7.70953E-03 | 3.398327E-03 | -5.911396E-04 | 0 |
| 5 | 0 | -1.774044E-02 | 1.114244E-02 | -8.412104E-03 | 3.928201E-03 | -5.330747E-04 | -2.233758E-04 | 0 |
| 6 | 0 | -1.047521E-01 | -5.338767E-03 | 1.266271E-02 | -1.084964E-03 | -1.347644E-03 | 0 | 0 |
| 7 | 0 | -7.172266E-02 | -1.704263E-02 | 3.367332E-02 | -1.864968E-02 | 3.007473E-03 | 0 | 0 |
| 8 | 0 | 2.701418E-02 | 7.438753E-03 | -1.987469E-02 | 2.191538E-02 | -1.629381E-02 | 4.906629E-03 | -4.552064E-04 |
| 9 | 0 | 4.510428E-03 | 2.112762E-02 | -3.90581E-02 | 3.441951E-02 | -1.654885E-02 | 3.517169E-03 | -2.179444E-04 |
| 10 | -9.513408 | 9.526052E-03 | -1.055262E-02 | -1.127278E-02 | 9.330208E-03 | -1.927536E-03 | -5.858296E-04 | 1.388762E-04 |
| 11 | 0 | 2.752707E-02 | -1.890998E-02 | -4.949452E-03 | 9.323745E-03 | -3.476116E-03 | 3.368697E-04 | 2.721256E-05 |
| 12 | -1 | -8.47198E-02 | 5.117806E-02 | -3.835797E-02 | 1.155769E-02 | 3.633475E-04 | -1.21613E-03 | 3.186663E-04 |
| 13 | 0 | -4.772999E-03 | 1.163544E-02 | -2.515107E-02 | 1.405819E-02 | -4.244921E-03 | 7.638757E-04 | -8.143673E-05 |
| 14 | -1 | -1.822094E-01 | 7.427701E-02 | -2.684964E-02 | 8.036824E-03 | -1.60968E-03 | 2.01343E-04 | -1.513545E-05 |
| 15 | -1 | -1.83242E-01 | 8.153634E-02 | -2.991474E-02 | 7.584544E-03 | -1.250846E-03 | 1.316853E-04 | -8.548754E-06 |

| surface | A18 | A20 |
|---|---|---|
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | -3.377138E-05 | 1.300412E-06 |
| 13 | 4.773803E-06 | -1.200065E-07 |
| 14 | 6.266069E-07 | -1.098847E-08 |
| 15 | 3.116102E-07 | -4.866188E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.51 | mm | 0.018 | printed | text |
| f_f1 | f/f1 |  | 0.77 |  | 0.0077 | printed | table 3 |
| f_f3 | f/f3 |  | 0.67 |  | 0.0067 | printed | table 3 |
| dist | distortion | image height 4.0 | -0.8 | % | 0.1 | plot | figure 4 |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/10281683.zmx` and
  `prescription_files/10281683.txt`. They were converted by a script.
- **Corrected** after the patent: the last radius is 1.7799, not 1.799, and four aspheres have terms
  in r^18 and r^20. The Zemax report of the library has the values before the correction, so it is
  not used here.
- The library uses a half field of 20 degrees and an entrance pupil of 2.75. The patent has 40.5
  degrees and f/1.68 with an aperture of about 2.68, which are used here. The printed focal length
  of 4.51 does not follow from the table, which gives 4.707. The printed f/f1 and f/f3 fit 4.707.
- The patent prints an Abbe number of 20.4 for lenses 2 and 4 in table 1 and 20.5 in table 3.
- The patent allows a second stop at surface 11, but prints no size for it.
- The plate in front of the image is a filter and does not count as an element.
- A second AI compared the numbers with the source and corrected: number of elements; f-number;
  entrance pupil; half field; r^6 term of surface 4; f/f3 added.
- **Doubtful value** `f` (calculated 4.70719): the reason is given in the notes above.
