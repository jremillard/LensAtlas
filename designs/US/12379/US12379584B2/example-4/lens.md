# Eyepiece for an electronic viewfinder, 5 elements, 19.39 mm

- lens: US12379584B2/example-4
- source: US12379584B2
- example: Example 4, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 19.39
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for the electronic viewfinder of a camera, by Fujifilm. It has 5 lens elements and 8
aspheric surfaces. The lenses move together to set the sight of the user, and the pupil lies 15 mm
behind the last cover glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 17.
- Aperture: not given in the text. No expected value depends on it. Use 4 mm diameter at the stop
  for drawings.
- Field: object heights up to 8.2.
- No image: the light leaves at -1, -5.5 and +3.5 diopters, as if from a point (minus) or toward a
  point (plus) at 1 m and 0.182 m in front of the eye; 0.286 m behind it. The last surface is the
  pupil of the eye.

| position | d4 | d14 |
|---|---|---|
| 1 | 2.8123 | 1.931 |
| 2 | 1.1316 | 3.6117 |
| 3 | 4.493 | 0.2504 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.519 / 64.9 | cover glass |
| 2 | infinity | 4 | air |  |
| 3 | infinity | 0.5 | 1.519 / 64.9 | cover glass |
| 4 | infinity | d4 | air |  |
| 5 | 62.1125 | 5.7691 | 1.88928 / 39.07 | element 1, asphere |
| 6 | -12.1523 | 1.4287 | air | asphere |
| 7 | -11.2287 | 1.9071 | 1.63351 / 23.63 | element 2, asphere |
| 8 | 24.1814 | 0.9461 | air | asphere |
| 9 | 104.4907 | 4.4817 | 1.66482 / 58.26 | element 3 |
| 10 | -37.1953 | 1 | air |  |
| 11 | -22.901 | 2.5301 | 1.8283 / 45.17 | element 4, asphere |
| 12 | -16.6005 | 0.3 | air | asphere |
| 13 | -92.6024 | 5.132 | 1.5348 / 63.66 | element 5, asphere |
| 14 | -22.7089 | d14 | air | asphere |
| 15 | infinity | 0.8 | 1.49023 / 57.5 | cover glass |
| 16 | infinity | 15 | air | to the image |
| 17 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -1.1241651E-04 | 6.3258085E-07 | -2.0752551E-09 | 2.456457E-12 | 3.8977466E-13 | -9.4717652E-16 | -3.5278168E-18 | -2.9376366E-19 | 1.7422313E-21 |
| 6 | 0 | 1.6186935E-04 | -3.3605759E-07 | 6.6864034E-09 | -6.6004739E-11 | 8.1786432E-13 | -3.4639416E-15 | 2.0169608E-17 | -1.9464914E-20 | -8.7726703E-22 |
| 7 | 0 | 2.3989912E-04 | -7.7039151E-07 | -5.931525E-09 | 1.1696304E-10 | -3.4757365E-13 | 9.2837781E-16 | -2.1821116E-17 | 5.6496847E-20 | 1.0144715E-21 |
| 8 | 0 | -9.3289679E-05 | -9.3496868E-08 | 8.3334389E-10 | 1.1889133E-12 | 6.0254344E-15 | 3.1521804E-18 | -3.736856E-19 | 1.0547603E-21 | -7.2377292E-24 |
| 11 | 0 | 2.742419E-05 | 3.0882736E-08 | 3.2509277E-10 | 4.1304834E-13 | 4.2712951E-15 | 2.4458592E-17 | 3.087067E-19 | -6.0896602E-22 | -2.8874275E-24 |
| 12 | 0 | 4.9847741E-05 | 1.2055883E-07 | 9.2338638E-11 | 4.7401633E-13 | 5.7617991E-15 | -1.2901153E-17 | 5.6841002E-20 | 1.3516202E-21 | 1.8588218E-24 |
| 13 | 0 | -6.5121037E-06 | 1.5990718E-07 | -2.6353951E-10 | -6.6495822E-13 | -6.709158E-15 | 2.9949803E-17 | 3.8293182E-19 | 2.0430187E-23 | -1.4675061E-24 |
| 14 | 0 | -2.4319913E-05 | 7.5331146E-08 | 6.7326843E-10 | -1.6602212E-12 | -9.8178281E-16 | 1.0096057E-17 | -1.4640725E-19 | 1.0716876E-21 | 3.2418834E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.39 | mm | 0.02 | printed | table 14 in text.md |
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | -1 | 1/m | 0.85 | printed | table 14 in text.md |
| f_2 | focal length | position 2 | 19.39 | mm | 0.02 | printed | table 14 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | -5.5 | 1/m | 0.85 | printed | table 14 in text.md |
| f_3 | focal length | position 3 | 19.39 | mm | 0.02 | printed | table 14 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | 3.5 | 1/m | 0.85 | printed | table 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the display, on surface 1.
- The patent prints the whole apparent field for each setting; at position 1 it is 44.99 degrees.
- KA of the patent is 1 plus the usual conic constant.
- At the pupil of the eye the table gives about 0.4 to 0.8 diopters less than printed at all three
  settings, although focal length and field agree. The patent may measure the diopters in another
  way.
- The table was read by an AI from the text of the patent and traced before it was taken.
