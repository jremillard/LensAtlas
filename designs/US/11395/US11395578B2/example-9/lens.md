# Rigid endoscope with relay lenses, 30 elements, 88.7 degrees

- lens: US11395578B2/example-9
- source: US11395578B2
- example: Example 9, in text.md
- type: endoscope with relay lenses
- elements: 30
- surfaces: sphere, even asphere, ideal lens
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.058
- half_field_deg: 44.35
- wavelength_um: 0.5876
- reading: AI

## Description

A rigid endoscope with relay lenses from the patent "Optical system for rigid endoscope and rigid
endoscope" by OLYMPUS CORPORATION. It has 30 lens elements. A complete rigid endoscope: objective,
relay lenses that hand the image on, eyepiece and a cover glass at each end. The first inner image
is at surface 14. An ideal thin lens at the eye pupil (surface 56) stands for the camera, so that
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

- Object at a distance of 16.8241 from surface 1.
- Stop: surface 42.
- Aperture: 2.240 mm diameter at the stop.
- Half field: 44.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.2355 | 1.76900/64.15 | 1.178 | C1, plane-parallel plate |
| 2 | sphere | infinity | 0.0673 | air | 1.178 |  |
| 3 | even asphere | 1.2164 | 0.3365 | 1.80625/40.91 | 0.858 | L-LAH53, asphere |
| 4 | even asphere | 0.3119 | 0.5249 | air | 0.538 | asphere |
| 5 | sphere | infinity | 1.7665 | 1.80610/40.95 | 1.228 | S-LAH53, plane-parallel plate |
| 6 | sphere | infinity | 3.6677 | 1.80625/40.91 | 1.228 | L-LAH53 |
| 7 | even asphere | -2.1868 | 0.2355 | air | 1.228 | asphere |
| 8 | sphere | 11.2702 | 1.1306 | 1.43875/94.66 | 1.228 | S-FPL55 |
| 9 | sphere | -1.9186 | 0.4038 | 1.58144/40.75 | 1.228 | S-TIL25 |
| 10 | sphere | -3.8443 | 0.3701 | air | 1.228 |  |
| 11 | sphere | infinity | 1.3459 | 1.84666/23.78 | 1.228 | S-TIH53 |
| 12 | sphere | 2.1434 | 4.2733 | 1.43875/94.66 | 1.228 | S-FPL55 |
| 13 | sphere | -3.4738 | 1.7295 | air | 1.228 |  |
| 14 | sphere | infinity | 1.8534 | air | 1.346 |  |
| 15 | sphere | 5.7548 | 11.1067 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 16 | sphere | infinity | 0.3222 | air | 1.262 |  |
| 17 | even asphere | 6.366 | 1.0786 | 1.43875/94.66 | 1.262 | S-FPL55, asphere |
| 18 | sphere | -3.2871 | 1.4781 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 19 | sphere | -6.4189 | 1.1964 | air | 1.262 |  |
| 20 | sphere | 6.4189 | 1.4781 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 21 | sphere | 3.2871 | 1.0786 | 1.43875/94.66 | 1.262 | S-FPL55 |
| 22 | even asphere | -6.366 | 0.3222 | air | 1.262 | asphere |
| 23 | sphere | infinity | 11.1067 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 24 | sphere | -5.7548 | 1.8534 | air | 1.262 |  |
| 25 | sphere | infinity | 1.8534 | air | 1.346 |  |
| 26 | sphere | 5.7548 | 11.1067 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 27 | sphere | infinity | 0.3222 | air | 1.262 |  |
| 28 | even asphere | 6.366 | 1.0786 | 1.43875/94.66 | 1.262 | S-FPL55, asphere |
| 29 | sphere | -3.2871 | 1.4781 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 30 | sphere | -6.4189 | 1.1964 | air | 1.262 |  |
| 31 | sphere | 6.4189 | 1.4781 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 32 | sphere | 3.2871 | 1.0786 | 1.43875/94.66 | 1.262 | S-FPL55 |
| 33 | even asphere | -6.366 | 0.3222 | air | 1.262 | asphere |
| 34 | sphere | infinity | 11.1067 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 35 | sphere | -5.7548 | 1.8534 | air | 1.262 |  |
| 36 | sphere | infinity | 1.8534 | air | 1.346 |  |
| 37 | sphere | 5.7548 | 11.1067 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 38 | sphere | infinity | 0.3222 | air | 1.262 |  |
| 39 | even asphere | 6.366 | 1.0786 | 1.43875/94.66 | 1.262 | S-FPL55, asphere |
| 40 | sphere | -3.2871 | 1.4781 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 41 | sphere | -6.4189 | 0.5982 | air | 1.262 |  |
| 42 | sphere | infinity | 0.5982 | air | 1.120 | stop |
| 43 | sphere | 6.4189 | 1.4781 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 44 | sphere | 3.2871 | 1.0786 | 1.43875/94.66 | 1.262 | S-FPL55 |
| 45 | even asphere | -6.366 | 0.3222 | air | 1.262 | asphere |
| 46 | sphere | infinity | 11.1067 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 47 | sphere | -5.7548 | 1.8534 | air | 1.262 |  |
| 48 | sphere | infinity | 5.4948 | air | 1.682 |  |
| 49 | sphere | 11.4027 | 1.5815 | 1.49700/81.54 | 1.682 | S-FPL51 |
| 50 | sphere | -7.871 | 0.2355 | air | 1.682 |  |
| 51 | sphere | infinity | 0.5047 | 1.83400/37.16 | 1.682 | S-LAH60 |
| 52 | sphere | 4.4661 | 3.3648 | 1.58913/61.14 | 1.682 | S-BAL35 |
| 53 | sphere | -6.798 | 2.0862 | air | 1.682 |  |
| 54 | sphere | infinity | 1.0094 | 1.76819/71.70 | 1.514 | C2, plane-parallel plate |
| 55 | sphere | infinity | 3.533 | air | 1.514 |  |
| 56 | ideal lens | infinity | 8.1568 | air | 1.024 | focal length 7.9621 |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | -0.749 | -2.5036E-01 | 7.7457E-02 |
| 4 | -0.81 | -1.4941E-01 | -1.7481E+00 |
| 7 | -0.349 | 5.4729E-03 | 0 |
| 17 | 2.0539 | -1.7858E-03 | 0 |
| 22 | 2.0539 | 1.7858E-03 | 0 |
| 28 | 2.0539 | -1.7858E-03 | 0 |
| 33 | 2.0539 | 1.7858E-03 | 0 |
| 39 | 2.0539 | -1.7858E-03 | 0 |
| 45 | 2.0539 | 1.7858E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray, magnitude | 44.35 deg | 1.022 | mm | 0.0204 | printed | data of Example 9 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Aperture: the radius of the stop, 1.12 mm, is printed in the table (column ER). The printed
  numerical aperture of 0.1257 at the first inner image gives 1.12 mm in the paraxial calculation.
- The table was read by an AI from the text of the patent and traced before it was taken.
