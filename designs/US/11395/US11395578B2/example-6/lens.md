# Rigid endoscope with relay lenses, 30 elements, 88.7 degrees

- lens: US11395578B2/example-6
- source: US11395578B2
- example: Example 6, in text.md
- type: endoscope with relay lenses
- elements: 30
- surfaces: sphere, even asphere, ideal lens
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.054
- half_field_deg: 44.35
- wavelength_um: 0.5876
- reading: AI

## Description

A rigid endoscope with relay lenses from the patent "Optical system for rigid endoscope and rigid
endoscope" by OLYMPUS CORPORATION. It has 30 lens elements. A complete rigid endoscope: objective,
relay lenses that hand the image on, eyepiece and a cover glass at each end. The first inner image
is at surface 14. An ideal thin lens at the eye pupil (surface 55) stands for the camera, so that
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

- Object at a distance of 16.7886 from surface 1.
- Stop: surface 42.
- Aperture: 2.156 mm diameter at the stop.
- Half field: 44.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.235 | 1.76900/64.15 | 1.175 | C1, plane-parallel plate |
| 2 | sphere | infinity | 0.0672 | air | 1.175 |  |
| 3 | even asphere | 1.1728 | 0.3541 | 1.90270/31.00 | 0.856 | L-LAH86, asphere |
| 4 | even asphere | 0.3243 | 0.5096 | air | 0.537 | asphere |
| 5 | sphere | infinity | 1.7628 | 1.80610/40.95 | 1.226 | S-LAH53, plane-parallel plate |
| 6 | sphere | infinity | 3.9654 | 1.80625/40.91 | 1.226 | L-LAH53 |
| 7 | even asphere | -2.2727 | 0.7512 | air | 1.226 | asphere |
| 8 | sphere | 4.9725 | 1.0926 | 1.43875/94.66 | 1.226 | S-FPL55 |
| 9 | sphere | -2.5109 | 0.409 | 1.68893/31.07 | 1.226 | S-TIM28 |
| 10 | sphere | -4.4812 | 0.6178 | air | 1.226 |  |
| 11 | sphere | -15.1435 | 0.4045 | 1.85478/24.80 | 1.226 | S-NBH56 |
| 12 | sphere | 2.0797 | 3.5206 | 1.43875/94.66 | 1.226 | S-FPL55 |
| 13 | sphere | -3.0405 | 2.3561 | air | 1.226 |  |
| 14 | sphere | infinity | 1.7393 | air | 1.343 |  |
| 15 | sphere | 6.0577 | 10.9529 | 1.58913/61.14 | 1.259 | S-BAL35 |
| 16 | sphere | infinity | 0.319 | air | 1.259 |  |
| 17 | even asphere | 6.4784 | 1.8803 | 1.43875/94.66 | 1.259 | S-FPL55, asphere |
| 18 | sphere | -3.5636 | 0.6715 | 1.75500/52.32 | 1.259 | S-YGH51 |
| 19 | sphere | -6.2561 | 1.6788 | air | 1.259 |  |
| 20 | sphere | 6.2561 | 0.6715 | 1.75500/52.32 | 1.259 | S-YGH51 |
| 21 | sphere | 3.5636 | 1.8803 | 1.43875/94.66 | 1.259 | S-FPL55 |
| 22 | even asphere | -6.4784 | 0.319 | air | 1.259 | asphere |
| 23 | sphere | infinity | 10.9529 | 1.58913/61.14 | 1.259 | S-BAL35 |
| 24 | sphere | -6.0577 | 1.7393 | air | 1.259 |  |
| 25 | sphere | infinity | 1.7393 | air | 1.343 |  |
| 26 | sphere | 6.0577 | 10.9529 | 1.58913/61.14 | 1.259 | S-BAL35 |
| 27 | sphere | infinity | 0.319 | air | 1.259 |  |
| 28 | even asphere | 6.4784 | 1.8803 | 1.43875/94.66 | 1.259 | S-FPL55, asphere |
| 29 | sphere | -3.5636 | 0.6715 | 1.75500/52.32 | 1.259 | S-YGH51 |
| 30 | sphere | -6.2561 | 1.6788 | air | 1.259 |  |
| 31 | sphere | 6.2561 | 0.6715 | 1.75500/52.32 | 1.259 | S-YGH51 |
| 32 | sphere | 3.5636 | 1.8803 | 1.43875/94.66 | 1.259 | S-FPL55 |
| 33 | even asphere | -6.4784 | 0.319 | air | 1.259 | asphere |
| 34 | sphere | infinity | 10.9529 | 1.58913/61.14 | 1.259 | S-BAL35 |
| 35 | sphere | -6.0577 | 1.7393 | air | 1.259 |  |
| 36 | sphere | infinity | 1.7393 | air | 1.343 |  |
| 37 | sphere | 6.0577 | 10.9529 | 1.58913/61.14 | 1.259 | S-BAL35 |
| 38 | sphere | infinity | 0.319 | air | 1.259 |  |
| 39 | even asphere | 6.4784 | 1.8803 | 1.43875/94.66 | 1.259 | S-FPL55, asphere |
| 40 | sphere | -3.563 | 0.6715 | 1.75500/52.32 | 1.259 | S-YGH51 |
| 41 | sphere | -6.2561 | 0.8394 | air | 1.259 |  |
| 42 | sphere | infinity | 0.8394 | air | 1.078 | stop |
| 43 | sphere | 6.2561 | 0.6715 | 1.75500/52.32 | 1.259 | S-YGH51 |
| 44 | sphere | 3.5636 | 1.8803 | 1.43875/94.66 | 1.259 | S-FPL55 |
| 45 | even asphere | -6.4784 | 0.319 | air | 1.259 | asphere |
| 46 | sphere | infinity | 10.9529 | 1.58913/61.14 | 1.259 | S-BAL35 |
| 47 | sphere | -6.0577 | 1.7393 | air | 1.259 |  |
| 48 | sphere | infinity | 7.1654 | air | 1.679 |  |
| 49 | sphere | 7.5661 | 0.4972 | 1.90270/31.00 | 1.679 | L-LAH86 |
| 50 | even asphere | 4.3579 | 0.0976 | 1.63387/23.38 | 1.679 | Resin B, asphere |
| 51 | sphere | 4.5592 | 1.3361 | 1.49700/81.54 | 1.679 | S-FPL51 |
| 52 | sphere | -5.056 | 3.4864 | air | 1.679 |  |
| 53 | sphere | infinity | 1.0073 | 1.76819/71.70 | 1.679 | C2, plane-parallel plate |
| 54 | sphere | infinity | 3.5256 | air | 1.679 |  |
| 55 | ideal lens | infinity | 8.144 | air | 1.107 | focal length 7.9487 |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | -1.0661 | -1.6336E-01 | 3.5822E-02 |
| 4 | -1.0366 | 8.1428E-01 | -5.0872E-01 |
| 7 | -0.4754 | 3.0963E-03 | 0 |
| 17 | 1.699 | -1.7979E-03 | 0 |
| 22 | 1.699 | 1.7979E-03 | 0 |
| 28 | 1.699 | -1.7979E-03 | 0 |
| 33 | 1.699 | 1.7979E-03 | 0 |
| 39 | 1.699 | -1.7979E-03 | 0 |
| 45 | 1.699 | 1.7979E-03 | 0 |
| 50 | -1.3463 | 3.2418E-03 | -4.1779E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray, magnitude | 44.35 deg | 1.021 | mm | 0.0204 | printed | data of Example 6 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Aperture: the radius of the stop, 1.078 mm, is printed in the table (column ER). The printed
  numerical aperture of 0.1258 at the first inner image gives 1.08 mm in the paraxial calculation.
- The table was read by an AI from the text of the patent and traced before it was taken.
