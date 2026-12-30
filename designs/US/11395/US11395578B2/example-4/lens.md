# Rigid endoscope with relay lenses, 32 elements, 89.5 degrees

- lens: US11395578B2/example-4
- source: US11395578B2
- example: Example 4, in text.md
- type: endoscope with relay lenses
- elements: 32
- surfaces: sphere, even asphere, diffractive, ideal lens
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.02
- half_field_deg: 44.75
- wavelength_um: 0.5876
- reading: AI

## Description

A rigid endoscope with relay lenses from the patent "Optical system for rigid endoscope and rigid
endoscope" by OLYMPUS CORPORATION. It has 32 lens elements. A complete rigid endoscope: objective,
relay lenses that hand the image on, eyepiece and a cover glass at each end. The first inner image
is at surface 14. An ideal thin lens at the eye pupil (surface 59) stands for the camera, so that
the light comes to a focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- An ideal lens is a thin lens without thickness and without errors: it changes the slope of a ray
  at the height h by -h / focal length.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.58756 um, first order. At another wavelength λ the path is φ λ / 0.58756 (λ in
  um). A negative C2 focuses.

## System

- Object at a distance of 16.7552 from surface 1.
- Stop: surface 45.
- Aperture: 2.346 mm diameter at the stop.
- Half field: 44.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.2346 | 1.76900/64.15 | 1.173 | C1, plane-parallel plate |
| 2 | sphere | infinity | 0.067 | air | 1.173 |  |
| 3 | even asphere | 1.4224 | 0.3128 | 1.80610/40.92 | 0.855 | S-LAH53, asphere |
| 4 | even asphere | 0.3389 | 0.4895 | air | 0.536 | asphere |
| 5 | sphere | infinity | 1.7593 | 1.80610/40.95 | 1.223 | S-LAH53, plane-parallel plate |
| 6 | sphere | infinity | 3.3532 | 1.80610/40.92 | 1.223 | S-LAH53 |
| 7 | even asphere | -2.086 | 0.3233 | air | 1.223 | asphere |
| 8 | sphere | -7.0178 | 0.4501 | 1.83400/37.16 | 1.223 | S-LAH60 |
| 9 | sphere | 5.1534 | 1.0057 | 1.49700/81.54 | 1.223 | S-FPL51 |
| 10 | sphere | -2.6464 | 1.9507 | air | 1.223 |  |
| 11 | sphere | 7.4119 | 0.8901 | 1.84666/23.78 | 1.223 | S-TIH53 |
| 12 | sphere | 2.1932 | 3.2295 | 1.49700/81.54 | 1.223 | S-FPL51 |
| 13 | sphere | -4.8427 | 2.2379 | air | 1.223 |  |
| 14 | sphere | infinity | 1.51 | air | 1.340 |  |
| 15 | sphere | 6.6964 | 8.1985 | 1.58913/61.14 | 1.257 | S-BAL35 |
| 16 | sphere | infinity | 2.9407 | air | 1.257 |  |
| 17 | sphere | 9.9783 | 0.8588 | 1.65160/58.55 | 1.257 | S-LAL7 |
| 18 | sphere | -3.5435 | 1.12 | 1.88300/40.76 | 1.257 | S-LAH58 |
| 19 | sphere | -9.5666 | 1.2704 | air | 1.257 |  |
| 20 | sphere | infinity | 0.3351 | 1.63387/23.38 | 1.257 | Resin B |
| 21 | sphere | infinity | 0.3351 | 1.69534/36.44 | 1.257 | Resin C, diffractive |
| 22 | sphere | infinity | 1.2704 | air | 1.257 |  |
| 23 | sphere | 9.5666 | 1.12 | 1.88300/40.76 | 1.257 | S-LAH58 |
| 24 | sphere | 3.5435 | 0.8588 | 1.65160/58.55 | 1.257 | S-LAL7 |
| 25 | sphere | -9.9783 | 2.9407 | air | 1.257 |  |
| 26 | sphere | infinity | 8.1985 | 1.58913/61.14 | 1.257 | S-BAL35 |
| 27 | sphere | -6.6964 | 1.51 | air | 1.257 |  |
| 28 | sphere | infinity | 1.7562 | air | 1.340 |  |
| 29 | sphere | 6.6964 | 8.1985 | 1.58913/61.14 | 1.257 | S-BAL35 |
| 30 | sphere | infinity | 2.9407 | air | 1.257 |  |
| 31 | sphere | 9.9783 | 0.8588 | 1.65160/58.55 | 1.257 | S-LAL7 |
| 32 | sphere | -3.5435 | 1.12 | 1.88300/40.76 | 1.257 | S-LAH58 |
| 33 | sphere | -9.5666 | 3.211 | air | 1.257 |  |
| 34 | sphere | 9.5666 | 1.12 | 1.88300/40.76 | 1.257 | S-LAH58 |
| 35 | sphere | 3.5435 | 0.8588 | 1.65160/58.55 | 1.257 | S-LAL7 |
| 36 | sphere | -9.9783 | 2.9407 | air | 1.257 |  |
| 37 | sphere | infinity | 8.1985 | 1.58913/61.14 | 1.257 | S-BAL35 |
| 38 | sphere | -6.6964 | 1.7562 | air | 1.257 |  |
| 39 | sphere | infinity | 1.7562 | air | 1.340 |  |
| 40 | sphere | 6.6964 | 8.1985 | 1.58913/61.14 | 1.257 | S-BAL35 |
| 41 | sphere | infinity | 2.9407 | air | 1.257 |  |
| 42 | sphere | 9.9783 | 0.8588 | 1.65160/58.55 | 1.257 | S-LAL7 |
| 43 | sphere | -3.5435 | 1.12 | 1.88300/40.76 | 1.257 | S-LAH58 |
| 44 | sphere | -9.5666 | 1.6055 | air | 1.257 |  |
| 45 | sphere | infinity | 1.6055 | air | 1.173 | stop |
| 46 | sphere | 9.5666 | 1.12 | 1.88300/40.76 | 1.257 | S-LAH58 |
| 47 | sphere | 3.5435 | 0.8588 | 1.65160/58.55 | 1.257 | S-LAL7 |
| 48 | sphere | -9.9783 | 2.9407 | air | 1.257 |  |
| 49 | sphere | infinity | 8.1985 | 1.58913/61.14 | 1.257 | S-BAL35 |
| 50 | sphere | -6.6964 | 1.7562 | air | 1.257 |  |
| 51 | sphere | infinity | 5.4204 | air | 1.676 |  |
| 52 | sphere | 11.2751 | 1.3885 | 1.43875/94.93 | 1.676 | S-FPL53 |
| 53 | sphere | -8.003 | 0.727 | air | 1.676 |  |
| 54 | sphere | 75.1448 | 0.4979 | 1.83400/37.16 | 1.676 | S-LAH60 |
| 55 | sphere | 4.6117 | 2.9738 | 1.58913/61.14 | 1.676 | S-BAL35 |
| 56 | sphere | -6.6702 | 1.7959 | air | 1.676 |  |
| 57 | sphere | infinity | 1.0053 | 1.76819/71.70 | 1.508 | C2, plane-parallel plate |
| 58 | sphere | infinity | 3.5186 | air | 1.508 |  |
| 59 | ideal lens | infinity | 8.1203 | air | 1.020 | focal length 7.925 |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0.114 | -2.211E-01 | 4.524E-02 |
| 4 | -0.7518 | -1.7207E-01 | -1.72E+00 |
| 7 | -0.6975 | 5.4384E-03 | -1.3278E-04 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 21 | -0.002992017 | 0.0003263978 | -5.571921e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray, magnitude | 44.75 deg | 1.021 | mm | 0.0204 | printed | data of Example 4 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Aperture: the radius of the stop, 1.173 mm, is printed in the table (column ER). The printed
  numerical aperture of 0.1257 at the first inner image gives 1.17 mm in the paraxial calculation.
- Diffractive surface: the patent describes it as an extra surface 21 (radius 167100, A4
  -3.2642e-07, A6 5.5723e-08) of a layer without thickness and with the index 1001. The path
  coefficients here are calculated from that: C2 = -1000/(2 R), Cn = -1000 An. The light passes the
  face between the two resins there. The numbers of the surfaces after it are lower by one than in
  the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
