# Rigid endoscope with relay lenses, 31 elements, 89.9 degrees

- lens: US11520135B2/example-6
- source: US11520135B2
- example: Example 6, in text.md
- type: endoscope with relay lenses
- elements: 31
- surfaces: sphere, even asphere, ideal lens
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.9865
- half_field_deg: 44.95
- wavelength_um: 0.5876
- reading: AI

## Description

A rigid endoscope with relay lenses from the patent "Objective optical system, and optical system
for rigid endoscope and rigid endoscope using the same" by OLYMPUS CORPORATION. It has 31 lens
elements. A complete rigid endoscope: objective, relay lenses that hand the image on, eyepiece and a
cover glass at each end. The first inner image is at surface 15. An ideal thin lens at the eye pupil
(surface 57) stands for the camera, so that the light comes to a focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- An ideal lens is a thin lens without thickness and without errors: it changes the slope of a ray
  at the height h by -h / focal length.

## System

- Object at a distance of 16.8189 from surface 1.
- Stop: surface 43.
- Aperture: 2.300 mm diameter at the stop.
- Half field: 44.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.2355 | 1.76900/64.15 | 1.177 | C1, plane-parallel plate |
| 2 | sphere | infinity | 0.0673 | air | 1.177 |  |
| 3 | even asphere | 1.7625 | 0.3364 | 1.80258/40.72 | 0.858 | L-LAH53-M, asphere |
| 4 | even asphere | 0.3519 | 0.5066 | air | 0.538 | asphere |
| 5 | sphere | infinity | 1.766 | 1.88300/40.76 | 1.208 | S-LAH58, plane-parallel plate |
| 6 | sphere | infinity | 3.5118 | 1.88300/40.76 | 1.208 | S-LAH58, plane-parallel plate |
| 7 | sphere | infinity | 0.5247 | 1.87933/40.60 | 1.208 | S-LAH58-M |
| 8 | even asphere | -2.6675 | 1.6091 | air | 1.208 | asphere |
| 9 | sphere | 6.666 | 1.0455 | 1.89286/20.36 | 1.208 | S-NPH4 |
| 10 | sphere | 2.1779 | 0.914 | 1.43875/94.66 | 1.208 | S-FPL55 |
| 11 | sphere | -5.1887 | 1.1148 | air | 1.208 |  |
| 12 | sphere | 10.7718 | 0.7503 | 1.51633/64.14 | 1.261 | S-BSL7 |
| 13 | sphere | 2.5437 | 1.9334 | 1.43875/94.66 | 1.261 | S-FPL55 |
| 14 | sphere | -5.753 | 2.4894 | air | 1.261 |  |
| 15 | sphere | infinity | 1.7323 | air | 1.346 |  |
| 16 | sphere | 5.7699 | 11.1004 | 1.58913/61.14 | 1.261 | S-BAL35 |
| 17 | sphere | infinity | 0.2624 | air | 1.261 |  |
| 18 | sphere | 7.5584 | 1.0865 | 1.43875/94.66 | 1.261 | S-FPL55 |
| 19 | sphere | -2.8266 | 1.5675 | 1.75500/52.32 | 1.261 | S-YGH51 |
| 20 | sphere | -5.4221 | 1.3656 | air | 1.236 |  |
| 21 | sphere | 5.4221 | 1.5675 | 1.75500/52.32 | 1.261 | S-YGH51 |
| 22 | sphere | 2.8266 | 1.0865 | 1.43875/94.66 | 1.261 | S-FPL55 |
| 23 | sphere | -7.5584 | 0.2624 | air | 1.261 |  |
| 24 | sphere | infinity | 11.1004 | 1.58913/61.14 | 1.261 | S-BAL35 |
| 25 | sphere | -5.7699 | 1.7323 | air | 1.261 |  |
| 26 | sphere | infinity | 1.7323 | air | 1.346 |  |
| 27 | sphere | 5.7699 | 11.1004 | 1.58913/61.14 | 1.261 | S-BAL35 |
| 28 | sphere | infinity | 0.2624 | air | 1.261 |  |
| 29 | sphere | 7.5584 | 1.0865 | 1.43875/94.66 | 1.261 | S-FPL55 |
| 30 | sphere | -2.8266 | 1.5675 | 1.75500/52.32 | 1.261 | S-YGH51 |
| 31 | sphere | -5.4221 | 1.3656 | air | 1.236 |  |
| 32 | sphere | 5.4221 | 1.5675 | 1.75500/52.32 | 1.261 | S-YGH51 |
| 33 | sphere | 2.8266 | 1.0865 | 1.43875/94.66 | 1.261 | S-FPL55 |
| 34 | sphere | -7.5584 | 0.2624 | air | 1.261 |  |
| 35 | sphere | infinity | 11.1004 | 1.58913/61.14 | 1.261 | S-BAL35 |
| 36 | sphere | -5.7699 | 1.7323 | air | 1.261 |  |
| 37 | sphere | infinity | 1.7323 | air | 1.346 |  |
| 38 | sphere | 5.7699 | 11.1004 | 1.58913/61.14 | 1.261 | S-BAL35 |
| 39 | sphere | infinity | 0.2624 | air | 1.261 |  |
| 40 | sphere | 7.5584 | 1.0865 | 1.43875/94.66 | 1.261 | S-FPL55 |
| 41 | sphere | -2.8266 | 1.5675 | 1.75500/52.32 | 1.261 | S-YGH51 |
| 42 | sphere | -5.4221 | 0.6828 | air | 1.261 |  |
| 43 | sphere | infinity | 0.6828 | air | 1.150 | stop |
| 44 | sphere | 5.4221 | 1.5675 | 1.75500/52.32 | 1.261 | S-YGH51 |
| 45 | sphere | 2.8266 | 1.0865 | 1.43875/94.66 | 1.261 | S-FPL55 |
| 46 | sphere | -7.5584 | 0.2624 | air | 1.261 |  |
| 47 | sphere | infinity | 11.1004 | 1.58913/61.14 | 1.261 | S-BAL35 |
| 48 | sphere | -5.7699 | 1.7323 | air | 1.261 |  |
| 49 | sphere | infinity | 5.493 | air | 1.682 |  |
| 50 | sphere | 11.3991 | 1.581 | 1.49700/81.54 | 1.682 | S-FPL51 |
| 51 | sphere | -7.8685 | 0.2355 | air | 1.682 |  |
| 52 | sphere | infinity | 0.5046 | 1.83400/37.16 | 1.682 | S-LAH60 |
| 53 | sphere | 4.4647 | 3.3638 | 1.58913/61.14 | 1.682 | S-BAL35 |
| 54 | sphere | -6.7958 | 2.0855 | air | 1.682 |  |
| 55 | sphere | infinity | 1.0091 | 1.76819/71.70 | 1.514 | C2, plane-parallel plate |
| 56 | sphere | infinity | 3.5319 | air | 1.514 |  |
| 57 | ideal lens | infinity | 8.154 | air | 1.023 | focal length 7.9509 |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | -0.3135 | -1.0093E-01 | 2.507E-02 |
| 4 | -0.7356 | -7.2706E-02 | -1.3322E+00 |
| 8 | 0.0836 | 5.023E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray, magnitude | 44.95 deg | 1.022 | mm | 0.0204 | printed | data of Example 6 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Surface 51: the table prints the radius 7.8685. Examples 1 to 5 have the same eyepiece with about
  -7.87 there, and only -7.8685 puts the image at the printed distance 8.154 (with 7.8685 it is at
  12.58) and gives the printed image height. -7.8685 is used.
- Aperture: the radius of the stop, 1.15 mm, is printed in the table (column ER). The printed
  numerical aperture of 0.1257 at the first inner image gives 1.15 mm in the paraxial calculation.
- The table was read by an AI from the text of the patent and traced before it was taken.
