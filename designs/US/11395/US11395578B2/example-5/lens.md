# Rigid endoscope with relay lenses, 33 elements, 88.7 degrees

- lens: US11395578B2/example-5
- source: US11395578B2
- example: Example 5, in text.md
- type: endoscope with relay lenses
- elements: 33
- surfaces: sphere, even asphere, diffractive, ideal lens
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.036
- half_field_deg: 44.35
- wavelength_um: 0.5876
- reading: AI

## Description

A rigid endoscope with relay lenses from the patent "Optical system for rigid endoscope and rigid
endoscope" by OLYMPUS CORPORATION. It has 33 lens elements. A complete rigid endoscope: objective,
relay lenses that hand the image on, eyepiece and a cover glass at each end. The first inner image
is at surface 15. An ideal thin lens at the eye pupil (surface 60) stands for the camera, so that
the light comes to a focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- An ideal lens is a thin lens without thickness and without errors: it changes the slope of a ray
  at the height h by -h / focal length.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 0.58756 um, first order. At another wavelength λ the path is φ λ / 0.58756 (λ
  in um). A negative C2 focuses.

## System

- Object at a distance of 16.7554 from surface 1.
- Stop: surface 46.
- Aperture: 2.316 mm diameter at the stop.
- Half field: 44.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.2346 | 1.76900/64.15 | 1.173 | C1, plane-parallel plate |
| 2 | sphere | infinity | 0.067 | air | 1.173 |  |
| 3 | even asphere | 1.6016 | 0.356 | 1.80610/40.92 | 0.855 | S-LAH53, asphere |
| 4 | even asphere | 0.3494 | 0.4729 | air | 0.536 | asphere |
| 5 | sphere | infinity | 1.7593 | 1.80610/40.95 | 1.223 | S-LAH53, plane-parallel plate |
| 6 | sphere | infinity | 3.4856 | 1.80610/40.92 | 1.223 | S-LAH53 |
| 7 | even asphere | -2.1241 | 0.3256 | air | 1.223 | asphere |
| 8 | sphere | -12.2822 | 0.3512 | 1.83400/37.16 | 1.223 | S-LAH60 |
| 9 | sphere | 4.8421 | 1.0832 | 1.43875/94.93 | 1.223 | S-FPL53 |
| 10 | sphere | -2.3841 | 1.4761 | air | 1.223 |  |
| 11 | sphere | 8.5709 | 1.0559 | 1.84666/23.78 | 1.223 | S-TIH53 |
| 12 | sphere | 2.0058 | 0.1731 | 1.63387/23.38 | 1.223 | Resin B |
| 13 | sphere | 2.2328 | 3.4056 | 1.43875/94.93 | 1.223 | S-FPL53 |
| 14 | sphere | -3.6645 | 1.9473 | air | 1.223 |  |
| 15 | sphere | infinity | 1.5038 | air | 1.340 |  |
| 16 | sphere | 6.7109 | 8.2074 | 1.58913/61.14 | 1.257 | S-BAL35 |
| 17 | sphere | infinity | 2.7639 | air | 1.257 |  |
| 18 | sphere | 9.5589 | 0.8673 | 1.65160/58.55 | 1.257 | S-LAL7 |
| 19 | sphere | -3.4911 | 1.22 | 1.88300/40.76 | 1.257 | S-LAH58 |
| 20 | sphere | -9.6094 | 1.3423 | air | 1.257 |  |
| 21 | sphere | infinity | 0.3351 | 1.63387/23.38 | 1.257 | Resin B |
| 22 | sphere | infinity | 0.3351 | 1.69534/36.44 | 1.257 | Resin C, diffractive |
| 23 | sphere | infinity | 1.3423 | air | 1.257 |  |
| 24 | sphere | 9.6094 | 1.22 | 1.88300/40.76 | 1.257 | S-LAH58 |
| 25 | sphere | 3.4911 | 0.8673 | 1.65160/58.55 | 1.257 | S-LAL7 |
| 26 | sphere | -9.5589 | 2.7639 | air | 1.257 |  |
| 27 | sphere | infinity | 8.2074 | 1.58913/61.14 | 1.257 | S-BAL35 |
| 28 | sphere | -6.7109 | 1.5038 | air | 1.257 |  |
| 29 | sphere | infinity | 1.7411 | air | 1.340 |  |
| 30 | sphere | 6.7109 | 8.2074 | 1.58913/61.14 | 1.257 | S-BAL35 |
| 31 | sphere | infinity | 2.7639 | air | 1.257 |  |
| 32 | sphere | 9.5589 | 0.8673 | 1.65160/58.55 | 1.257 | S-LAL7 |
| 33 | sphere | -3.4911 | 1.22 | 1.88300/40.76 | 1.257 | S-LAH58 |
| 34 | sphere | -9.6094 | 3.3548 | air | 1.257 |  |
| 35 | sphere | 9.6094 | 1.22 | 1.88300/40.76 | 1.257 | S-LAH58 |
| 36 | sphere | 3.4911 | 0.8673 | 1.65160/58.55 | 1.257 | S-LAL7 |
| 37 | sphere | -9.5589 | 2.7639 | air | 1.257 |  |
| 38 | sphere | infinity | 8.2074 | 1.58913/61.14 | 1.257 | S-BAL35 |
| 39 | sphere | -6.7109 | 1.7411 | air | 1.257 |  |
| 40 | sphere | infinity | 1.7411 | air | 1.340 |  |
| 41 | sphere | 6.7109 | 8.2074 | 1.58913/61.14 | 1.257 | S-BAL35 |
| 42 | sphere | infinity | 2.7639 | air | 1.257 |  |
| 43 | sphere | 9.5589 | 0.8673 | 1.65160/58.55 | 1.257 | S-LAL7 |
| 44 | sphere | -3.4911 | 1.22 | 1.88300/40.76 | 1.257 | S-LAH58 |
| 45 | sphere | -9.6094 | 1.6774 | air | 1.257 |  |
| 46 | sphere | infinity | 1.6774 | air | 1.158 | stop |
| 47 | sphere | 9.6094 | 1.22 | 1.88300/40.76 | 1.257 | S-LAH58 |
| 48 | sphere | 3.4911 | 0.8673 | 1.65160/58.55 | 1.257 | S-LAL7 |
| 49 | sphere | -9.5589 | 2.7639 | air | 1.257 |  |
| 50 | sphere | infinity | 8.2074 | 1.58913/61.14 | 1.257 | S-BAL35 |
| 51 | sphere | -6.7109 | 1.7411 | air | 1.257 |  |
| 52 | sphere | infinity | 5.4205 | air | 1.676 |  |
| 53 | sphere | 11.2752 | 1.3885 | 1.43875/94.93 | 1.676 | S-FPL53 |
| 54 | sphere | -8.0031 | 0.727 | air | 1.676 |  |
| 55 | sphere | 75.1455 | 0.4979 | 1.83400/37.16 | 1.676 | S-LAH60 |
| 56 | sphere | 4.6117 | 2.9738 | 1.58913/61.14 | 1.676 | S-BAL35 |
| 57 | sphere | -6.6703 | 1.7959 | air | 1.676 |  |
| 58 | sphere | infinity | 1.0053 | 1.76819/71.70 | 1.508 | C2, plane-parallel plate |
| 59 | sphere | infinity | 3.5186 | air | 1.508 |  |
| 60 | ideal lens | infinity | 8.1204 | air | 1.020 | focal length 7.9254 |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0.3843 | -1.5201E-01 | 3.9171E-03 |
| 4 | -0.8382 | 2.1019E-01 | -9.9216E-01 |
| 7 | -0.8573 | 5.3385E-03 | 2.6808E-05 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 22 | -0.002956629 | 0.0004001128 | -6.788338e-05 | 1.575093e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray, magnitude | 44.35 deg | 1.021 | mm | 0.0204 | printed | data of Example 5 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Aperture: the radius of the stop, 1.158 mm, is printed in the table (column ER). The printed
  numerical aperture of 0.1257 at the first inner image gives 1.16 mm in the paraxial calculation.
- Diffractive surface: the patent describes it as an extra surface 22 (radius 169100, A4
  -4.0014e-07, A6 6.7888e-08, A8 -1.5752e-09) of a layer without thickness and with the index 1001.
  The path coefficients here are calculated from that: C2 = -1000/(2 R), Cn = -1000 An. The light
  passes the face between the two resins there. The numbers of the surfaces after it are lower by
  one than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
