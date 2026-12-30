# Rigid endoscope with relay lenses, 37 elements, 89.9 degrees

- lens: US11520135B2/example-2
- source: US11520135B2
- example: Example 2, in text.md
- type: endoscope with relay lenses
- elements: 37
- surfaces: sphere, even asphere, ideal lens
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.04
- half_field_deg: 44.95
- wavelength_um: 0.5876
- reading: AI

## Description

A rigid endoscope with relay lenses from the patent "Objective optical system, and optical system
for rigid endoscope and rigid endoscope using the same" by OLYMPUS CORPORATION. It has 37 lens
elements. A complete rigid endoscope: objective, relay lenses that hand the image on, eyepiece and a
cover glass at each end. The first inner image is at surface 15. An ideal thin lens at the eye pupil
(surface 63) stands for the camera, so that the light comes to a focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- An ideal lens is a thin lens without thickness and without errors: it changes the slope of a ray
  at the height h by -h / focal length.

## System

- Object at a distance of 16.8197 from surface 1.
- Stop: surface 48.
- Aperture: 2.264 mm diameter at the stop.
- Half field: 44.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.2355 | 1.76900/64.15 | 1.177 | C1, plane-parallel plate |
| 2 | sphere | infinity | 0.0673 | air | 1.177 |  |
| 3 | even asphere | 1.307 | 0.3364 | 1.80625/40.91 | 0.858 | L-LAH53, asphere |
| 4 | even asphere | 0.319 | 0.5201 | air | 0.538 | asphere |
| 5 | sphere | infinity | 1.7661 | 1.88300/40.76 | 1.228 | S-LAH58, plane-parallel plate |
| 6 | sphere | infinity | 3.3639 | 1.88300/40.76 | 1.228 | S-LAH58, plane-parallel plate |
| 7 | sphere | infinity | 0.6728 | 1.88300/40.76 | 1.228 | S-LAH58 |
| 8 | even asphere | -2.3183 | 0.1682 | air | 1.228 | asphere |
| 9 | sphere | 19.0162 | 1.012 | 1.59522/67.74 | 1.228 | S-FPM2 |
| 10 | sphere | -2.594 | 0.4037 | 1.85478/24.80 | 1.228 | S-NBH56 |
| 11 | sphere | -7.7939 | 1.6481 | air | 1.228 |  |
| 12 | sphere | infinity | 0.4037 | 1.69895/30.13 | 1.228 | S-TIM35 |
| 13 | sphere | 2.1235 | 3.5799 | 1.43875/94.66 | 1.228 | S-FPL55 |
| 14 | sphere | -3.6172 | 1.7164 | air | 1.228 |  |
| 15 | sphere | infinity | 1.6315 | air | 1.346 |  |
| 16 | sphere | 5.9168 | 10.7646 | 1.58913/61.14 | 1.261 | S-BAL35 |
| 17 | sphere | infinity | 0.6997 | air | 1.261 |  |
| 18 | sphere | 6.4187 | 1.6315 | 1.49700/81.54 | 1.261 | S-FPL51 |
| 19 | sphere | -3.4729 | 0.1413 | 1.60397/28.60 | 1.261 | ResinA |
| 20 | even asphere | -2.9149 | 1.3119 | 1.80625/40.91 | 1.261 | L-LAH53, asphere |
| 21 | sphere | -6.8974 | 0.5046 | air | 1.236 |  |
| 22 | sphere | 6.8974 | 1.3119 | 1.80625/40.91 | 1.261 | L-LAH53 |
| 23 | even asphere | 2.9149 | 0.1413 | 1.60397/28.60 | 1.261 | ResinA, asphere |
| 24 | sphere | 3.4729 | 1.6315 | 1.49700/81.54 | 1.261 | S-FPL51 |
| 25 | sphere | -6.4187 | 0.6997 | air | 1.261 |  |
| 26 | sphere | infinity | 10.7646 | 1.58913/61.14 | 1.261 | S-BAL35 |
| 27 | sphere | -5.9168 | 1.6315 | air | 1.261 |  |
| 28 | sphere | infinity | 1.6315 | air | 1.346 |  |
| 29 | sphere | 5.916 | 10.7646 | 1.58913/61.14 | 1.261 | S-BAL35 |
| 30 | sphere | infinity | 0.6997 | air | 1.261 |  |
| 31 | sphere | 6.4187 | 1.6315 | 1.49700/81.54 | 1.261 | S-FPL51 |
| 32 | sphere | -3.4729 | 0.1413 | 1.60397/28.60 | 1.261 | ResinA |
| 33 | even asphere | -2.9149 | 1.3119 | 1.80625/40.91 | 1.261 | L-LAH53, asphere |
| 34 | sphere | -6.8974 | 0.5046 | air | 1.236 |  |
| 35 | sphere | 6.8974 | 1.3119 | 1.80625/40.91 | 1.261 | L-LAH53 |
| 36 | even asphere | 2.9149 | 0.1413 | 1.60397/28.60 | 1.261 | ResinA, asphere |
| 37 | sphere | 3.4729 | 1.6315 | 1.49700/81.54 | 1.261 | S-FPL51 |
| 38 | sphere | -6.4187 | 0.6997 | air | 1.261 |  |
| 39 | sphere | infinity | 10.7646 | 1.58913/61.14 | 1.261 | S-BAL35 |
| 40 | sphere | -5.9168 | 1.6315 | air | 1.261 |  |
| 41 | sphere | infinity | 1.6315 | air | 1.346 |  |
| 42 | sphere | 5.9168 | 10.7646 | 1.58913/61.14 | 1.261 | S-BAL35 |
| 43 | sphere | infinity | 0.6997 | air | 1.261 |  |
| 44 | sphere | 6.4187 | 1.6315 | 1.49700/81.54 | 1.261 | S-FPL51 |
| 45 | sphere | -3.4729 | 0.1413 | 1.60397/28.60 | 1.261 | ResinA |
| 46 | even asphere | -2.9149 | 1.3119 | 1.80625/40.91 | 1.261 | L-LAH53, asphere |
| 47 | sphere | -6.8974 | 0.2523 | air | 1.261 |  |
| 48 | sphere | infinity | 0.2523 | air | 1.132 | stop |
| 49 | sphere | 6.8974 | 1.3119 | 1.80625/40.91 | 1.261 | L-LAH53 |
| 50 | even asphere | 2.9149 | 0.1413 | 1.60397/28.60 | 1.261 | ResinA, asphere |
| 51 | sphere | 3.4729 | 1.6315 | 1.49700/81.54 | 1.261 | S-FPL51 |
| 52 | sphere | -6.4187 | 0.6997 | air | 1.261 |  |
| 53 | sphere | infinity | 10.7646 | 1.58913/61.14 | 1.261 | S-BAL35 |
| 54 | sphere | -5.9168 | 1.6315 | air | 1.261 |  |
| 55 | sphere | infinity | 5.4933 | air | 1.682 |  |
| 56 | sphere | 11.3997 | 1.5811 | 1.49700/81.54 | 1.682 | S-FPL51 |
| 57 | sphere | -7.8689 | 0.2355 | air | 1.682 |  |
| 58 | sphere | infinity | 0.5046 | 1.83400/37.16 | 1.682 | S-LAH60 |
| 59 | sphere | 4.465 | 3.3639 | 1.58913/61.14 | 1.682 | S-BAL35 |
| 60 | sphere | -6.7962 | 2.0856 | air | 1.682 |  |
| 61 | sphere | infinity | 1.0092 | 1.76819/71.70 | 1.514 | C2, plane-parallel plate |
| 62 | sphere | infinity | 3.5322 | air | 1.514 |  |
| 63 | ideal lens | infinity | 8.1546 | air | 1.024 | focal length 7.95829 |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | -1.3092 | -1.6738E-01 | 4.6466E-02 |
| 4 | -1.0441 | 9.0726E-01 | -5.8418E-01 |
| 8 | -0.5063 | 2.1582E-03 | 0 |
| 20 | -0.232 | -1.6626E-03 | 0 |
| 23 | -0.232 | 1.6626E-03 | 0 |
| 33 | -0.232 | -1.6626E-03 | 0 |
| 36 | -0.232 | 1.6626E-03 | 0 |
| 46 | -0.232 | -1.6626E-03 | 0 |
| 50 | -0.232 | 1.6626E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray, magnitude | 44.95 deg | 1.022 | mm | 0.0204 | printed | data of Example 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Aperture: the radius of the stop, 1.132 mm, is printed in the table (column ER). The printed
  numerical aperture of 0.1258 at the first inner image gives 1.13 mm in the paraxial calculation.
- The table was read by an AI from the text of the patent and traced before it was taken.
