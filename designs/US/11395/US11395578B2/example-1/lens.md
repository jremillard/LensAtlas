# Rigid endoscope with relay lenses, 36 elements, 88.7 degrees

- lens: US11395578B2/example-1
- source: US11395578B2
- example: Example 1, in text.md
- type: endoscope with relay lenses
- elements: 36
- surfaces: sphere, even asphere, ideal lens
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.059
- half_field_deg: 44.35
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

- Object at a distance of 16.835 from surface 1.
- Stop: surface 47.
- Aperture: 2.266 mm diameter at the stop.
- Half field: 44.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.2357 | 1.76900/64.15 | 1.178 | C1, plane-parallel plate |
| 2 | sphere | infinity | 0.0673 | air | 1.178 |  |
| 3 | even asphere | 1.2172 | 0.3367 | 1.80625/40.91 | 0.859 | L-LAH53, asphere |
| 4 | even asphere | 0.3121 | 0.5253 | air | 0.539 | asphere |
| 5 | sphere | infinity | 1.7677 | 1.80610/40.95 | 1.229 | S-LAH53, plane-parallel plate |
| 6 | sphere | infinity | 3.67 | 1.80625/40.91 | 1.229 | L-LAH53 |
| 7 | even asphere | -2.1882 | 0.2357 | air | 1.229 | asphere |
| 8 | sphere | 11.2774 | 1.1313 | 1.43875/94.66 | 1.229 | S-FPL55 |
| 9 | sphere | -1.9199 | 0.404 | 1.58144/40.75 | 1.229 | S-TIL25 |
| 10 | sphere | -3.8468 | 0.3704 | air | 1.229 |  |
| 11 | sphere | infinity | 1.3468 | 1.84666/23.78 | 1.229 | S-TIH53 |
| 12 | sphere | 2.1448 | 4.2761 | 1.43875/94.66 | 1.229 | S-FPL55 |
| 13 | sphere | -3.4761 | 1.7306 | air | 1.229 |  |
| 14 | sphere | infinity | 1.633 | air | 1.347 |  |
| 15 | sphere | 5.9222 | 10.7744 | 1.58913/61.14 | 1.263 | S-BAL35 |
| 16 | sphere | infinity | 0.7003 | air | 1.263 |  |
| 17 | sphere | 6.4246 | 1.633 | 1.49700/81.54 | 1.263 | S-FPL51 |
| 18 | sphere | -3.4761 | 0.1414 | 1.60397/28.60 | 1.263 | Resin A |
| 19 | even asphere | -2.9175 | 1.3131 | 1.80625/40.91 | 1.263 | L-LAH53, asphere |
| 20 | sphere | -6.9037 | 0.505 | air | 1.263 |  |
| 21 | sphere | 6.9037 | 1.3131 | 1.80625/40.91 | 1.263 | L-LAH53 |
| 22 | even asphere | 2.9175 | 0.1414 | 1.60397/28.60 | 1.263 | Resin A, asphere |
| 23 | sphere | 3.4761 | 1.633 | 1.49700/81.54 | 1.263 | S-FPL51 |
| 24 | sphere | -6.4246 | 0.7003 | air | 1.263 |  |
| 25 | sphere | infinity | 10.7744 | 1.58913/61.14 | 1.263 | S-BAL35 |
| 26 | sphere | -5.9222 | 1.633 | air | 1.263 |  |
| 27 | sphere | infinity | 1.633 | air | 1.347 |  |
| 28 | sphere | 5.9222 | 10.7744 | 1.58913/61.14 | 1.263 | S-BAL35 |
| 29 | sphere | infinity | 0.7003 | air | 1.263 |  |
| 30 | sphere | 6.4246 | 1.633 | 1.49700/81.54 | 1.263 | S-FPL51 |
| 31 | sphere | -3.4761 | 0.1414 | 1.60397/28.60 | 1.263 | Resin A |
| 32 | even asphere | -2.9175 | 1.3131 | 1.80625/40.91 | 1.263 | L-LAH53, asphere |
| 33 | sphere | -6.9037 | 0.505 | air | 1.263 |  |
| 34 | sphere | 6.9037 | 1.3131 | 1.80625/40.91 | 1.263 | L-LAH53 |
| 35 | even asphere | 2.9175 | 0.1414 | 1.60397/28.60 | 1.263 | Resin A, asphere |
| 36 | sphere | 3.4761 | 1.633 | 1.49700/81.54 | 1.263 | S-FPL51 |
| 37 | sphere | -6.4246 | 0.7003 | air | 1.263 |  |
| 38 | sphere | infinity | 10.7744 | 1.58913/61.14 | 1.263 | S-BAL35 |
| 39 | sphere | -5.9222 | 1.633 | air | 1.263 |  |
| 40 | sphere | infinity | 1.633 | air | 1.347 |  |
| 41 | sphere | 5.9222 | 10.7744 | 1.58913/61.14 | 1.263 | S-BAL35 |
| 42 | sphere | infinity | 0.7003 | air | 1.263 |  |
| 43 | sphere | 6.4246 | 1.633 | 1.49700/81.54 | 1.263 | S-FPL51 |
| 44 | sphere | -3.4761 | 0.1414 | 1.60397/28.60 | 1.263 | Resin A |
| 45 | even asphere | -2.9175 | 1.3131 | 1.80625/40.91 | 1.263 | L-LAH53, asphere |
| 46 | sphere | -6.9037 | 0.2525 | air | 1.263 |  |
| 47 | sphere | infinity | 0.2525 | air | 1.133 | stop |
| 48 | sphere | 6.9037 | 1.3131 | 1.80625/40.91 | 1.263 | L-LAH53 |
| 49 | even asphere | 2.9175 | 0.1414 | 1.60397/28.60 | 1.263 | Resin A, asphere |
| 50 | sphere | 3.4761 | 1.633 | 1.49700/81.54 | 1.263 | S-FPL51 |
| 51 | sphere | -6.4246 | 0.7003 | air | 1.263 |  |
| 52 | sphere | infinity | 10.7744 | 1.58913/61.14 | 1.263 | S-BAL35 |
| 53 | sphere | -5.9222 | 1.633 | air | 1.263 |  |
| 54 | sphere | infinity | 5.4983 | air | 1.684 |  |
| 55 | sphere | 11.4101 | 1.5825 | 1.49700/81.54 | 1.684 | S-FPL51 |
| 56 | sphere | -7.8761 | 0.2357 | air | 1.684 |  |
| 57 | sphere | infinity | 0.5051 | 1.83400/37.16 | 1.684 | S-LAH60 |
| 58 | sphere | 4.469 | 3.367 | 1.58913/61.14 | 1.684 | S-BAL35 |
| 59 | sphere | -6.8024 | 2.0875 | air | 1.684 |  |
| 60 | sphere | infinity | 1.0101 | 1.76819/71.70 | 1.515 | C2, plane-parallel plate |
| 61 | sphere | infinity | 3.5354 | air | 1.515 |  |
| 62 | ideal lens | infinity | 8.1621 | air | 1.025 | focal length 7.9694 |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | -0.749 | -2.4988E-01 | 7.7207E-02 |
| 4 | -0.81 | -1.4912E-01 | -1.7424E+00 |
| 7 | -0.349 | 5.4623E-03 | 0 |
| 19 | -0.232 | -1.6581E-03 | 0 |
| 22 | -0.232 | 1.6581E-03 | 0 |
| 32 | -0.232 | -1.6581E-03 | 0 |
| 35 | -0.232 | 1.6581E-03 | 0 |
| 45 | -0.232 | -1.6581E-03 | 0 |
| 49 | -0.232 | 1.6581E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray, magnitude | 44.35 deg | 1.022 | mm | 0.0204 | printed | data of Example 1 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Aperture: the radius of the stop, 1.133 mm, is printed in the table (column ER). The printed
  numerical aperture of 0.1257 at the first inner image gives 1.13 mm in the paraxial calculation.
- The table was read by an AI from the text of the patent and traced before it was taken.
