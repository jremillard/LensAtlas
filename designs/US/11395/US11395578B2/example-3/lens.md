# Rigid endoscope with relay lenses, 37 elements, 90.7 degrees

- lens: US11395578B2/example-3
- source: US11395578B2
- example: Example 3, in text.md
- type: endoscope with relay lenses
- elements: 37
- surfaces: sphere, even asphere, ideal lens
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.031
- half_field_deg: 45.35
- wavelength_um: 0.5876
- reading: AI

## Description

A rigid endoscope with relay lenses from the patent "Optical system for rigid endoscope and rigid
endoscope" by OLYMPUS CORPORATION. It has 37 lens elements. A complete rigid endoscope: objective,
relay lenses that hand the image on, eyepiece and a cover glass at each end. The first inner image
is at surface 14. An ideal thin lens at the eye pupil (surface 63) stands for the camera, so that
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

- Object at a distance of 16.7947 from surface 1.
- Stop: surface 47.
- Aperture: 2.286 mm diameter at the stop.
- Half field: 45.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.2351 | 1.76900/64.15 | 1.176 | C1, plane-parallel plate |
| 2 | sphere | infinity | 0.0672 | air | 1.176 |  |
| 3 | even asphere | 1.1823 | 0.3133 | 1.80610/40.92 | 0.857 | S-LAH53, asphere |
| 4 | even asphere | 0.3078 | 0.5235 | air | 0.537 | asphere |
| 5 | sphere | infinity | 1.7634 | 1.80610/40.95 | 1.226 | S-LAH53, plane-parallel plate |
| 6 | sphere | infinity | 3.6605 | 1.80610/40.92 | 1.226 | S-LAH53 |
| 7 | even asphere | -2.1281 | 0.2948 | air | 1.226 | asphere |
| 8 | sphere | 15.8161 | 1.0071 | 1.43875/94.93 | 1.226 | S-FPL53 |
| 9 | sphere | -2.0899 | 0.4191 | 1.83400/37.16 | 1.226 | S-LAH60 |
| 10 | sphere | -3.1527 | 0.5491 | air | 1.226 |  |
| 11 | sphere | -35.141 | 1.0914 | 1.84666/23.78 | 1.226 | S-TIH53 |
| 12 | sphere | 2.4529 | 3.9709 | 1.43875/94.93 | 1.226 | S-FPL53 |
| 13 | sphere | -3.4576 | 2.2092 | air | 1.226 |  |
| 14 | sphere | infinity | 1.6795 | air | 1.344 |  |
| 15 | sphere | 6.0237 | 10.121 | 1.58913/61.14 | 1.260 | S-BAL35 |
| 16 | sphere | infinity | 0.9862 | air | 1.260 |  |
| 17 | sphere | 7.3073 | 0.9653 | 1.49700/81.54 | 1.260 | S-FPL51 |
| 18 | sphere | -3.2525 | 0.1679 | 1.63387/23.38 | 1.260 | Resin B |
| 19 | even asphere | -3.0687 | 1.5449 | 1.80610/40.88 | 1.260 | L-LAH53, asphere |
| 20 | sphere | -6.644 | 1.887 | air | 1.260 |  |
| 21 | sphere | 6.644 | 1.5449 | 1.80610/40.88 | 1.260 | L-LAH53 |
| 22 | even asphere | 3.0687 | 0.1679 | 1.63387/23.38 | 1.260 | Resin B, asphere |
| 23 | sphere | 3.2525 | 0.9653 | 1.49700/81.54 | 1.260 | S-FPL51 |
| 24 | sphere | -7.3073 | 0.9862 | air | 1.260 |  |
| 25 | sphere | infinity | 10.121 | 1.58913/61.14 | 1.260 | S-BAL35 |
| 26 | sphere | -6.0237 | 1.6795 | air | 1.260 |  |
| 27 | sphere | infinity | 1.6795 | air | 1.344 |  |
| 28 | sphere | 6.0237 | 10.121 | 1.58913/61.14 | 1.260 | S-BAL35 |
| 29 | sphere | infinity | 0.9862 | air | 1.260 |  |
| 30 | sphere | 7.3073 | 0.9653 | 1.49700/81.54 | 1.260 | S-FPL51 |
| 31 | sphere | -3.2525 | 0.1679 | 1.63387/23.38 | 1.260 | Resin B |
| 32 | even asphere | -3.0687 | 1.5449 | 1.80610/40.88 | 1.260 | L-LAH53, asphere |
| 33 | sphere | -6.644 | 1.887 | air | 1.260 |  |
| 34 | sphere | 6.644 | 1.5449 | 1.80610/40.88 | 1.260 | L-LAH53 |
| 35 | even asphere | 3.0687 | 0.1679 | 1.63387/23.38 | 1.260 | Resin B, asphere |
| 36 | sphere | 3.2525 | 0.9653 | 1.49700/81.54 | 1.260 | S-FPL51 |
| 37 | sphere | -7.3073 | 0.9862 | air | 1.260 |  |
| 38 | sphere | infinity | 10.121 | 1.58913/61.14 | 1.260 | S-BAL35 |
| 39 | sphere | -6.0237 | 1.6795 | air | 1.260 |  |
| 40 | sphere | infinity | 1.6795 | air | 1.344 |  |
| 41 | sphere | 6.0237 | 10.121 | 1.58913/61.14 | 1.260 | S-BAL35 |
| 42 | sphere | infinity | 0.9862 | air | 1.260 |  |
| 43 | sphere | 7.3073 | 0.9653 | 1.49700/81.54 | 1.260 | S-FPL51 |
| 44 | sphere | -3.2525 | 0.1679 | 1.63387/23.38 | 1.260 | Resin B |
| 45 | even asphere | -3.0687 | 1.5449 | 1.80610/40.88 | 1.260 | L-LAH53, asphere |
| 46 | sphere | -6.644 | 0.9435 | air | 1.260 |  |
| 47 | sphere | infinity | 0.9435 | air | 1.14 | stop |
| 48 | sphere | 6.644 | 1.5449 | 1.80610/40.88 | 1.260 | L-LAH53 |
| 49 | even asphere | 3.0687 | 0.1679 | 1.63387/23.38 | 1.260 | Resin B, asphere |
| 50 | sphere | 3.2525 | 0.9653 | 1.49700/81.54 | 1.260 | S-FPL51 |
| 51 | sphere | -7.3073 | 0.9862 | air | 1.260 |  |
| 52 | sphere | infinity | 10.121 | 1.58913/61.14 | 1.260 | S-BAL35 |
| 53 | sphere | -6.0237 | 1.6795 | air | 1.260 |  |
| 54 | sphere | infinity | 5.9688 | air | 1.646 |  |
| 55 | sphere | 24.7053 | 0.9283 | 1.43875/94.93 | 1.679 | S-FPL53 |
| 56 | sphere | -6.7559 | 0.5497 | air | 1.679 |  |
| 57 | sphere | 46.327 | 0.5401 | 1.67270/32.10 | 1.679 | S-TIM25 |
| 58 | sphere | 4.0212 | 0.1347 | 1.63387/23.38 | 1.679 | Resin B |
| 59 | sphere | 5.1273 | 2.4088 | 1.48749/70.23 | 1.624 | S-FSL5 |
| 60 | sphere | -6.3689 | 2.226 | air | 1.679 |  |
| 61 | sphere | infinity | 1.0077 | 1.76820/71.70 | 1.679 | CG3, plane-parallel plate |
| 62 | sphere | infinity | 3.5269 | air | 1.679 |  |
| 63 | ideal lens | infinity | 8.1411 | air | 1.127 | focal length 7.9452 |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -1.066 | -2.546E-01 | 8.4252E-02 | 0 |
| 4 | -0.8249 | -1.2575E-01 | -2.0645E+00 | 0 |
| 7 | -0.4472 | 5.2867E-03 | 0 | 0 |
| 19 | 0 | -8.3572E-04 | 8.9291E-05 | 1.4906E-05 |
| 22 | 0 | 8.3572E-04 | -8.9291E-05 | -1.4906E-05 |
| 32 | 0 | -8.3572E-04 | 8.9291E-05 | 1.4906E-05 |
| 35 | 0 | 8.3572E-04 | -8.9291E-05 | -1.4906E-05 |
| 45 | 0 | -8.3572E-04 | 8.9291E-05 | 1.4906E-05 |
| 49 | 0 | 8.3572E-04 | -8.9291E-05 | -1.4906E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray, magnitude | 45.35 deg | 1.024 | mm | 0.0205 | printed | data of Example 3 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Aperture: the table gives 1.234 mm as the radius of the stop. The printed numerical aperture of
  0.1257 at the first inner image needs 1.14 mm, and in all the other examples of the two sister
  patents both agree. Probably a digit is misprinted (1.134). 1.14 mm is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
