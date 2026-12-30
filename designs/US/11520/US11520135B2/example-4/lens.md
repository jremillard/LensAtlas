# Rigid endoscope with relay lenses, 31 elements, 87.7 degrees

- lens: US11520135B2/example-4
- source: US11520135B2
- example: Example 4, in text.md
- type: endoscope with relay lenses
- elements: 31
- surfaces: sphere, even asphere, conic, ideal lens
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.048
- half_field_deg: 43.85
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

- Object at a distance of 16.8228 from surface 1.
- Stop: surface 43.
- Aperture: 2.226 mm diameter at the stop.
- Half field: 43.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.2355 | 1.76900/64.15 | 1.178 | C1, plane-parallel plate |
| 2 | sphere | infinity | 0.0673 | air | 1.178 |  |
| 3 | even asphere | 1.4961 | 0.3365 | 1.80258/40.72 | 0.858 | L-LAH53-M, asphere |
| 4 | even asphere | 0.3268 | 0.5107 | air | 0.538 | asphere |
| 5 | sphere | infinity | 1.7664 | 1.88300/40.76 | 1.208 | S-LAH58, plane-parallel plate |
| 6 | sphere | infinity | 3.5126 | 1.88300/40.76 | 1.208 | S-LAH58, plane-parallel plate |
| 7 | sphere | infinity | 0.5249 | 1.87933/40.60 | 1.208 | S-LAH58-M |
| 8 | even asphere | -2.5674 | 0.439 | air | 1.208 | asphere |
| 9 | sphere | 12.4246 | 0.7023 | 2.00330/28.27 | 1.208 | S-LAH79 |
| 10 | sphere | 3.2173 | 0.8392 | 1.43875/94.66 | 1.208 | S-FPL55 |
| 11 | sphere | -3.0361 | 2.353 | air | 1.208 |  |
| 12 | sphere | 11.1975 | 0.4017 | 1.80000/29.84 | 1.262 | S-NBH55 |
| 13 | sphere | 2.5079 | 3.4709 | 1.43875/94.66 | 1.262 | S-FPL55 |
| 14 | sphere | -4.3535 | 1.6185 | air | 1.262 |  |
| 15 | sphere | infinity | 1.8875 | air | 1.346 |  |
| 16 | sphere | 5.7712 | 11.1031 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 17 | sphere | infinity | 0.2961 | air | 1.262 |  |
| 18 | even asphere | 6.3563 | 1.0767 | 1.43747/94.28 | 1.262 | S-FPL55-M, asphere |
| 19 | sphere | -3.2818 | 1.3828 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 20 | sphere | -6.3604 | 1.3794 | air | 1.236 |  |
| 21 | sphere | 6.3604 | 1.3828 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 22 | sphere | 3.2818 | 1.0767 | 1.43747/94.28 | 1.262 | S-FPL55-M |
| 23 | even asphere | -6.3563 | 0.2961 | air | 1.262 | asphere |
| 24 | sphere | infinity | 11.1031 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 25 | sphere | -5.7712 | 1.8875 | air | 1.262 |  |
| 26 | sphere | infinity | 1.8875 | air | 1.346 |  |
| 27 | sphere | 5.7712 | 11.1031 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 28 | sphere | infinity | 0.2961 | air | 1.262 |  |
| 29 | even asphere | 6.3563 | 1.0767 | 1.43747/94.28 | 1.262 | S-FPL55-M, asphere |
| 30 | sphere | -3.2818 | 1.3828 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 31 | sphere | -6.3604 | 1.3794 | air | 1.236 |  |
| 32 | sphere | 6.3604 | 1.3828 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 33 | sphere | 3.2818 | 1.0767 | 1.43747/94.28 | 1.262 | S-FPL55-M |
| 34 | even asphere | -6.3563 | 0.2961 | air | 1.262 | asphere |
| 35 | sphere | infinity | 11.1031 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 36 | sphere | -5.7712 | 1.8875 | air | 1.262 |  |
| 37 | sphere | infinity | 1.8875 | air | 1.346 |  |
| 38 | sphere | 5.7712 | 11.1031 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 39 | sphere | infinity | 0.2961 | air | 1.262 |  |
| 40 | even asphere | 6.3563 | 1.0767 | 1.43747/94.28 | 1.262 | S-FPL55-M, asphere |
| 41 | sphere | -3.2818 | 1.3828 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 42 | sphere | -6.3604 | 0.6897 | air | 1.262 |  |
| 43 | sphere | infinity | 0.6897 | air | 1.113 | stop |
| 44 | sphere | 6.3604 | 1.3828 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 45 | sphere | 3.2818 | 1.0767 | 1.43747/94.28 | 1.262 | S-FPL55-M |
| 46 | even asphere | -6.3563 | 0.2961 | air | 1.262 | asphere |
| 47 | sphere | infinity | 11.1031 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 48 | sphere | -5.7712 | 1.8875 | air | 1.262 |  |
| 49 | sphere | infinity | 5.4943 | air | 1.682 |  |
| 50 | sphere | 11.4018 | 1.5813 | 1.49700/81.54 | 1.682 | S-FPL51 |
| 51 | sphere | -7.8704 | 0.2355 | air | 1.682 |  |
| 52 | sphere | infinity | 0.5047 | 1.83400/37.16 | 1.682 | S-LAH60 |
| 53 | sphere | 4.4658 | 3.3646 | 1.58913/61.14 | 1.682 | S-BAL35 |
| 54 | sphere | -6.7974 | 2.086 | air | 1.682 |  |
| 55 | sphere | infinity | 1.0094 | 1.76819/71.70 | 1.514 | C2, plane-parallel plate |
| 56 | sphere | infinity | 3.5328 | air | 1.514 |  |
| 57 | ideal lens | infinity | 8.156 | air | 1.025 | focal length 7.9572 |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0.0846 | -1.8088E-01 | 2.2653E-02 |
| 4 | -0.8324 | 1.3905E-01 | -1.1893E+00 |
| 8 | -0.3217 | 5.1401E-03 | 0 |
| 18 | 2.071 | -1.7948E-03 | 0 |
| 23 | 2.071 | 1.7948E-03 | 0 |
| 29 | 2.071 | -1.7948E-03 | 0 |
| 34 | 2.071 | 1.7948E-03 | 0 |
| 40 | 2.071 | -1.7948E-03 | 0 |
| 46 | 2.071 | 1.7948E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray, magnitude | 43.85 deg | 1.022 | mm | 0.0204 | printed | data of Example 4 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Aperture: the radius of the stop, 1.113 mm, is printed in the table (column ER). The printed
  numerical aperture of 0.1259 at the first inner image gives 1.12 mm in the paraxial calculation.
- The table was read by an AI from the text of the patent and traced before it was taken.
