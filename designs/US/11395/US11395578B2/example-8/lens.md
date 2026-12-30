# Rigid endoscope with relay lenses, 30 elements, 85.5 degrees

- lens: US11395578B2/example-8
- source: US11395578B2
- example: Example 8, in text.md
- type: endoscope with relay lenses
- elements: 30
- surfaces: sphere, even asphere, ideal lens
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.106
- half_field_deg: 42.75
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

- Object at a distance of 16.8224 from surface 1.
- Stop: surface 42.
- Aperture: 2.160 mm diameter at the stop.
- Half field: 42.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.2355 | 1.76900/64.15 | 1.178 | C1, plane-parallel plate |
| 2 | sphere | infinity | 0.0673 | air | 1.178 |  |
| 3 | even asphere | 0.8171 | 0.3548 | 1.88300/40.76 | 0.858 | S-LAH58, asphere |
| 4 | even asphere | 0.2865 | 0.5569 | air | 0.538 | asphere |
| 5 | sphere | infinity | 1.7664 | 1.80610/40.95 | 1.228 | S-LAH53, plane-parallel plate |
| 6 | sphere | infinity | 3.7975 | 1.80625/40.91 | 1.228 | L-LAH53 |
| 7 | even asphere | -2.0914 | 0.2108 | air | 1.228 | asphere |
| 8 | sphere | 3.2838 | 1.0463 | 1.43875/94.66 | 1.228 | S-FPL55 |
| 9 | sphere | -3.1988 | 0.3926 | 1.58144/40.75 | 1.228 | S-TIL25 |
| 10 | sphere | -24.6797 | 0.1824 | air | 1.228 |  |
| 11 | sphere | -14.2786 | 0.3693 | 1.85478/24.80 | 1.228 | S-NBH56 |
| 12 | sphere | 2.223 | 3.8235 | 1.43875/94.66 | 1.228 | S-FPL55 |
| 13 | sphere | -2.9956 | 2.227 | air | 1.228 |  |
| 14 | sphere | infinity | 1.7428 | air | 1.346 |  |
| 15 | sphere | 6.0699 | 10.975 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 16 | sphere | infinity | 0.3196 | air | 1.262 |  |
| 17 | even asphere | 6.4914 | 1.8841 | 1.43875/94.66 | 1.262 | S-FPL55, asphere |
| 18 | sphere | -3.5707 | 0.6729 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 19 | sphere | -6.2687 | 1.6822 | air | 1.262 |  |
| 20 | sphere | 6.2687 | 0.6729 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 21 | sphere | 3.5707 | 1.8841 | 1.43875/94.66 | 1.262 | S-FPL55 |
| 22 | even asphere | -6.4914 | 0.3196 | air | 1.262 | asphere |
| 23 | sphere | infinity | 10.975 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 24 | sphere | -6.0699 | 1.7428 | air | 1.262 |  |
| 25 | sphere | infinity | 1.7428 | air | 1.346 |  |
| 26 | sphere | 6.0699 | 10.975 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 27 | sphere | infinity | 0.3196 | air | 1.262 |  |
| 28 | even asphere | 6.4914 | 1.8841 | 1.43875/94.66 | 1.262 | S-FPL55, asphere |
| 29 | sphere | -3.5707 | 0.6729 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 30 | sphere | -6.2687 | 1.6822 | air | 1.262 |  |
| 31 | sphere | 6.2687 | 0.6729 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 32 | sphere | 3.5707 | 1.8841 | 1.43875/94.66 | 1.262 | S-FPL55 |
| 33 | even asphere | -6.4914 | 0.3196 | air | 1.262 | asphere |
| 34 | sphere | infinity | 10.975 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 35 | sphere | -6.0699 | 1.7428 | air | 1.262 |  |
| 36 | sphere | infinity | 1.7428 | air | 1.346 |  |
| 37 | sphere | 6.0699 | 10.975 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 38 | sphere | infinity | 0.3196 | air | 1.262 |  |
| 39 | even asphere | 6.4914 | 1.8841 | 1.43875/94.66 | 1.262 | S-FPL55, asphere |
| 40 | sphere | -3.5707 | 0.6729 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 41 | sphere | -6.2687 | 0.8411 | air | 1.262 |  |
| 42 | sphere | infinity | 0.8411 | air | 1.080 | stop |
| 43 | sphere | 6.2687 | 0.6729 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 44 | sphere | 3.5707 | 1.8841 | 1.43875/94.66 | 1.262 | S-FPL55 |
| 45 | even asphere | -6.4914 | 0.3196 | air | 1.262 | asphere |
| 46 | sphere | infinity | 10.975 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 47 | sphere | -6.0699 | 1.7428 | air | 1.262 |  |
| 48 | sphere | infinity | 5.4942 | air | 1.682 |  |
| 49 | sphere | 11.4016 | 1.5813 | 1.49700/81.54 | 1.682 | S-FPL51 |
| 50 | sphere | -7.8702 | 0.2355 | air | 1.682 |  |
| 51 | sphere | infinity | 0.5047 | 1.83400/37.16 | 1.682 | S-LAH60 |
| 52 | sphere | 4.4657 | 3.3645 | 1.58913/61.14 | 1.682 | S-BAL35 |
| 53 | sphere | -6.7973 | 2.086 | air | 1.682 |  |
| 54 | sphere | infinity | 1.0093 | 1.76819/71.70 | 1.514 | C2, plane-parallel plate |
| 55 | sphere | infinity | 3.5327 | air | 1.514 |  |
| 56 | ideal lens | infinity | 8.1559 | air | 1.024 | focal length 7.9575 |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | -0.7305 | -3.3444E-01 | 3.1901E-02 |
| 4 | -1.2851 | 1.8355E+00 | -2.0877E+00 |
| 7 | -0.6198 | 1.9588E-03 | 0 |
| 17 | 1.699 | -1.787E-03 | 0 |
| 22 | 1.699 | 1.787E-03 | 0 |
| 28 | 1.699 | -1.787E-03 | 0 |
| 33 | 1.699 | 1.787E-03 | 0 |
| 39 | 1.699 | -1.787E-03 | 0 |
| 45 | 1.699 | 1.787E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray, magnitude | 42.75 deg | 1.022 | mm | 0.0204 | printed | data of Example 8 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Aperture: the radius of the stop, 1.08 mm, is printed in the table (column ER). The printed
  numerical aperture of 0.1259 at the first inner image gives 1.08 mm in the paraxial calculation.
- The table was read by an AI from the text of the patent and traced before it was taken.
