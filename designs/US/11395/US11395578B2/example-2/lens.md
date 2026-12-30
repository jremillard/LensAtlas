# Rigid endoscope with relay lenses, 36 elements, 90.8 degrees

- lens: US11395578B2/example-2
- source: US11395578B2
- example: Example 2, in text.md
- type: endoscope with relay lenses
- elements: 36
- surfaces: sphere, even asphere, ideal lens
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.02
- half_field_deg: 45.4
- wavelength_um: 0.5876
- reading: AI

## Description

A rigid endoscope with relay lenses from the patent "Optical system for rigid endoscope and rigid
endoscope" by OLYMPUS CORPORATION. It has 36 lens elements. A complete rigid endoscope: objective,
relay lenses that hand the image on, eyepiece and a cover glass at each end. The first inner image
is at surface 14. An ideal thin lens at the eye pupil (surface 62) stands for the camera, so that
the light comes to a focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- An ideal lens is a thin lens without thickness and without errors: it changes the slope of a ray
  at the height h by -h / focal length.

## System

- Object at a distance of 16.7487 from surface 1.
- Stop: surface 47.
- Aperture: 2.268 mm diameter at the stop.
- Half field: 45.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.2345 | 1.76900/64.15 | 1.172 | C1, plane-parallel plate |
| 2 | sphere | infinity | 0.067 | air | 1.172 |  |
| 3 | even asphere | 1.1498 | 0.3072 | 1.80625/40.91 | 0.854 | L-LAH53, asphere |
| 4 | even asphere | 0.3068 | 0.5299 | air | 0.536 | asphere |
| 5 | sphere | infinity | 1.7586 | 1.80610/40.92 | 1.223 | S-LAH53, plane-parallel plate |
| 6 | sphere | infinity | 3.9649 | 1.80625/40.91 | 1.223 | L-LAH53 |
| 7 | even asphere | -2.2266 | 0.2843 | air | 1.223 | asphere |
| 8 | sphere | 14.4427 | 1.0042 | 1.43875/94.66 | 1.223 | S-FPL55 |
| 9 | sphere | -1.9952 | 0.4278 | 1.58144/40.75 | 1.223 | S-TIL25 |
| 10 | sphere | -3.9063 | 0.4677 | air | 1.223 |  |
| 11 | sphere | -39.7623 | 1.0781 | 1.84666/23.78 | 1.223 | S-TIH53 |
| 12 | sphere | 2.5175 | 4.0417 | 1.43875/94.66 | 1.223 | S-FPL55 |
| 13 | sphere | -3.6497 | 2.2937 | air | 1.223 |  |
| 14 | sphere | infinity | 1.6581 | air | 1.340 |  |
| 15 | sphere | 5.9696 | 9.9822 | 1.58913/61.14 | 1.256 | S-BAL35 |
| 16 | sphere | infinity | 0.8374 | air | 1.256 |  |
| 17 | sphere | 7.0864 | 2.0098 | 1.49700/81.54 | 1.256 | S-FPL51 |
| 18 | sphere | -3.2184 | 0.1005 | 1.63387/23.38 | 1.256 | Resin B |
| 19 | even asphere | -2.9863 | 1.4739 | 1.80625/40.91 | 1.256 | L-LAH53, asphere |
| 20 | sphere | -6.5189 | 0.603 | air | 1.256 |  |
| 21 | sphere | 6.5189 | 1.4739 | 1.80625/40.91 | 1.256 | L-LAH53 |
| 22 | even asphere | 2.9863 | 0.1005 | 1.63387/23.38 | 1.256 | Resin B, asphere |
| 23 | sphere | 3.2184 | 2.0098 | 1.49700/81.54 | 1.256 | S-FPL51 |
| 24 | sphere | -7.0864 | 0.8374 | air | 1.256 |  |
| 25 | sphere | infinity | 9.9822 | 1.58913/61.14 | 1.256 | S-BAL35 |
| 26 | sphere | -5.9696 | 1.6581 | air | 1.256 |  |
| 27 | sphere | infinity | 1.6581 | air | 1.340 |  |
| 28 | sphere | 5.9696 | 9.9822 | 1.58913/61.14 | 1.256 | S-BAL35 |
| 29 | sphere | infinity | 0.8374 | air | 1.256 |  |
| 30 | sphere | 7.0864 | 2.0098 | 1.49700/81.54 | 1.256 | S-FPL51 |
| 31 | sphere | -3.2184 | 0.1005 | 1.63387/23.38 | 1.256 | Resin B |
| 32 | even asphere | -2.9863 | 1.4739 | 1.80625/40.91 | 1.256 | L-LAH53, asphere |
| 33 | sphere | -6.5189 | 0.603 | air | 1.256 |  |
| 34 | sphere | 6.5189 | 1.4739 | 1.80625/40.91 | 1.256 | L-LAH53 |
| 35 | even asphere | 2.9863 | 0.1005 | 1.63387/23.38 | 1.256 | Resin B, asphere |
| 36 | sphere | 3.2184 | 2.0098 | 1.49700/81.54 | 1.256 | S-FPL51 |
| 37 | sphere | -7.0864 | 0.8374 | air | 1.256 |  |
| 38 | sphere | infinity | 9.9822 | 1.58913/61.14 | 1.256 | S-BAL35 |
| 39 | sphere | -5.9696 | 1.6581 | air | 1.256 |  |
| 40 | sphere | infinity | 1.6581 | air | 1.340 |  |
| 41 | sphere | 5.9696 | 9.9822 | 1.58913/61.14 | 1.256 | S-BAL35 |
| 42 | sphere | infinity | 0.8374 | air | 1.256 |  |
| 43 | sphere | 7.0864 | 2.0098 | 1.49700/81.54 | 1.256 | S-FPL51 |
| 44 | sphere | -3.2184 | 0.1005 | 1.63387/23.38 | 1.256 | Resin B |
| 45 | even asphere | -2.9863 | 1.4739 | 1.80625/40.91 | 1.256 | L-LAH53, asphere |
| 46 | sphere | -6.5189 | 0.3015 | air | 1.256 |  |
| 47 | sphere | infinity | 0.3015 | air | 1.134 | stop |
| 48 | sphere | 6.5189 | 1.4739 | 1.80625/40.91 | 1.256 | L-LAH53 |
| 49 | even asphere | 2.9863 | 0.1005 | 1.63387/23.38 | 1.256 | Resin B, asphere |
| 50 | sphere | 3.2184 | 2.0098 | 1.49700/81.54 | 1.256 | S-FPL51 |
| 51 | sphere | -7.0864 | 0.8374 | air | 1.256 |  |
| 52 | sphere | infinity | 9.9822 | 1.58913/61.14 | 1.256 | S-BAL35 |
| 53 | sphere | -5.9696 | 1.6581 | air | 1.256 |  |
| 54 | sphere | infinity | 5.4183 | air | 1.675 |  |
| 55 | sphere | 11.2707 | 1.388 | 1.43875/94.93 | 1.675 | S-FPL53 |
| 56 | sphere | -7.9999 | 0.7267 | air | 1.675 |  |
| 57 | sphere | 75.1156 | 0.4977 | 1.83400/37.16 | 1.675 | S-LAH60 |
| 58 | sphere | 4.6099 | 2.9726 | 1.58913/61.14 | 1.675 | S-BAL35 |
| 59 | sphere | -6.6676 | 1.7952 | air | 1.675 |  |
| 60 | sphere | infinity | 1.0049 | 1.76819/71.70 | 1.507 | C2, plane-parallel plate |
| 61 | sphere | infinity | 3.5172 | air | 1.507 |  |
| 62 | ideal lens | infinity | 8.1168 | air | 1.020 | focal length 7.9139 |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | -1.0661 | -2.4766E-01 | 7.175E-02 |
| 4 | -1.001 | 6.8696E-01 | -1.1963E+00 |
| 7 | -0.3709 | 5.4465E-03 | 0 |
| 19 | -0.243 | -1.7267E-03 | 0 |
| 22 | -0.243 | 1.7267E-03 | 0 |
| 32 | -0.243 | -1.7267E-03 | 0 |
| 35 | -0.243 | 1.7267E-03 | 0 |
| 45 | -0.243 | -1.7267E-03 | 0 |
| 49 | -0.243 | 1.7267E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray, magnitude | 45.4 deg | 1.021 | mm | 0.0204 | printed | data of Example 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Aperture: the radius of the stop, 1.134 mm, is printed in the table (column ER). The printed
  numerical aperture of 0.1258 at the first inner image gives 1.14 mm in the paraxial calculation.
- The table was read by an AI from the text of the patent and traced before it was taken.
