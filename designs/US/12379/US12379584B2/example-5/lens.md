# Eyepiece for an electronic viewfinder, 5 elements, 19.85 mm

- lens: US12379584B2/example-5
- source: US12379584B2
- example: Example 5, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 19.85
- half_field_deg: 22.11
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
| 1 | 2.7368 | 2.0513 |
| 2 | 0.9728 | 3.8153 |
| 3 | 4.5009 | 0.2872 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.519 / 64.9 | cover glass |
| 2 | infinity | 4 | air |  |
| 3 | infinity | 0.5 | 1.519 / 64.9 | cover glass |
| 4 | infinity | d4 | air |  |
| 5 | 91.2714 | 5.9727 | 1.81419 / 46.58 | element 1, asphere |
| 6 | -12.9687 | 2.7621 | air | asphere |
| 7 | -11.459 | 1.9376 | 1.63351 / 23.63 | element 2, asphere |
| 8 | 30.3958 | 0.6469 | air | asphere |
| 9 | 129.9633 | 5 | 1.84894 / 43.11 | element 3 |
| 10 | -29.1941 | 1 | air |  |
| 11 | -19.7343 | 3.2619 | 1.5348 / 55.73 | element 4, asphere |
| 12 | -15.4743 | 0.3 | air | asphere |
| 13 | 58.6895 | 3.5314 | 1.5348 / 55.73 | element 5, asphere |
| 14 | -54.4633 | d14 | air | asphere |
| 15 | infinity | 0.8 | 1.49023 / 57.5 | cover glass |
| 16 | infinity | 15 | air | to the image |
| 17 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -7.3161793E-05 | 6.9590098E-07 | -4.8010885E-09 | -3.0059996E-11 | 4.7060542E-13 | 6.6340937E-16 | 8.0601429E-18 | -2.9305557E-19 | 1.1025385E-21 |
| 6 | 0 | 1.2207733E-04 | -2.9771266E-07 | 2.7839277E-09 | -5.1962503E-11 | 7.7582376E-13 | -4.0120314E-15 | 1.147209E-17 | -1.0355433E-20 | -3.5789848E-23 |
| 7 | 0 | 1.3351513E-04 | -1.3452777E-06 | 5.5544522E-09 | 9.3840037E-11 | -7.1334645E-13 | 1.3183463E-15 | -1.6554576E-17 | 1.8282185E-19 | 5.314616E-22 |
| 8 | 0 | -9.691137E-05 | -2.9313704E-08 | 1.2479973E-09 | -3.677443E-13 | 4.7019832E-15 | 1.2099431E-17 | 1.7130576E-19 | 1.7875629E-21 | -1.641571E-23 |
| 11 | 0 | 8.3086888E-05 | -1.492808E-07 | 6.8786231E-10 | 2.577086E-12 | 2.4476134E-15 | 1.3375941E-17 | 2.910118E-19 | -1.7680782E-21 | 3.5278875E-25 |
| 12 | 0 | 5.9298715E-05 | 2.4345533E-07 | 5.481008E-11 | -3.739816E-13 | 4.1925906E-15 | -1.7777804E-17 | 1.4320086E-19 | 1.2641328E-21 | -3.8441184E-24 |
| 13 | 0 | -3.3216744E-06 | 3.116347E-07 | -1.8847096E-09 | 1.2753669E-12 | -8.93104E-15 | 2.251278E-17 | 6.5920817E-19 | -1.3090387E-21 | -6.7773483E-24 |
| 14 | 0 | 1.4096775E-05 | -7.981742E-08 | 2.4123938E-09 | -1.2860226E-11 | -2.9968047E-16 | 6.5425761E-17 | 2.2596921E-19 | -7.9128784E-22 | 4.3214278E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.85 | mm | 0.02 | printed | table 18 in text.md |
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | -1 | 1/m | 0.85 | printed | table 18 in text.md |
| f_2 | focal length | position 2 | 19.85 | mm | 0.02 | printed | table 18 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | -5.5 | 1/m | 0.85 | printed | table 18 in text.md |
| f_3 | focal length | position 3 | 19.85 | mm | 0.02 | printed | table 18 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | 3.5 | 1/m | 0.85 | printed | table 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the display, on surface 1.
- The patent prints the whole apparent field for each setting; at position 1 it is 44.23 degrees.
- KA of the patent is 1 plus the usual conic constant.
- At the pupil of the eye the table gives about 0.4 to 0.8 diopters less than printed at all three
  settings, although focal length and field agree. The patent may measure the diopters in another
  way.
- The table was read by an AI from the text of the patent and traced before it was taken.
