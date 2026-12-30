# Rigid endoscope with relay lenses, 18 elements, 76.9 degrees

- lens: US11395578B2/example-10
- source: US11395578B2
- example: Example 10, in text.md
- type: endoscope with relay lenses
- elements: 18
- surfaces: sphere, ideal lens
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.593
- half_field_deg: 38.45
- wavelength_um: 0.5876
- reading: AI

## Description

A rigid endoscope with relay lenses from the patent "Optical system for rigid endoscope and rigid
endoscope" by OLYMPUS CORPORATION. It has 18 lens elements. A complete rigid endoscope: objective,
relay lenses that hand the image on, eyepiece and a cover glass at each end. The first inner image
is at surface 14. An ideal thin lens at the eye pupil (surface 34) stands for the camera, so that
the light comes to a focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- An ideal lens is a thin lens without thickness and without errors: it changes the slope of a ray
  at the height h by -h / focal length.

## System

- Object at a distance of 16.7648 from surface 1.
- Stop: surface 20.
- Aperture: 2.464 mm diameter at the stop.
- Half field: 38.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.2347 | 1.76900/64.15 | 1.174 | C1, plane-parallel plate |
| 2 | sphere | infinity | 0.1676 | air | 1.174 |  |
| 3 | sphere | -4.3196 | 0.3353 | 1.88300/40.76 | 0.855 | S-LAH58 |
| 4 | sphere | 0.8493 | 0.2079 | air | 0.536 |  |
| 5 | sphere | infinity | 1.8944 | 1.88300/40.76 | 1.224 | S-LAH58, plane-parallel plate |
| 6 | sphere | infinity | 2.0285 | 1.88300/40.76 | 1.224 | S-LAH58 |
| 7 | sphere | -2.277 | 0.285 | air | 1.224 |  |
| 8 | sphere | 8.4749 | 2.5818 | 1.49700/81.54 | 1.224 | S-FPL51 |
| 9 | sphere | -1.9551 | 0.5029 | 1.80518/25.42 | 1.224 | S-TIH6 |
| 10 | sphere | -6.2472 | 1.4418 | air | 1.224 |  |
| 11 | sphere | 6.9423 | 0.5029 | 1.74951/35.33 | 1.224 | S-NBH51 |
| 12 | sphere | 2.3437 | 4.9959 | 1.65160/58.55 | 1.224 | S-LAL7 |
| 13 | sphere | -8.2211 | 1.0528 | air | 1.224 |  |
| 14 | sphere | infinity | 1.8575 | air | 1.341 |  |
| 15 | sphere | 6.774 | 13.1503 | 1.58913/61.14 | 1.257 | S-BAL35 |
| 16 | sphere | infinity | 0.3185 | air | 1.257 |  |
| 17 | sphere | 8.9229 | 1.6094 | 1.49700/81.54 | 1.257 | S-FPL51 |
| 18 | sphere | -3.4485 | 0.5029 | 1.75500/52.32 | 1.257 | S-YGH51 |
| 19 | sphere | -7.0653 | 1.0897 | air | 1.257 |  |
| 20 | sphere | infinity | 1.0897 | air | 1.232 | stop |
| 21 | sphere | 7.0653 | 0.5029 | 1.75500/52.32 | 1.257 | S-YGH51 |
| 22 | sphere | 3.4485 | 1.6094 | 1.49700/81.54 | 1.257 | S-FPL51 |
| 23 | sphere | -8.9229 | 0.3185 | air | 1.257 |  |
| 24 | sphere | infinity | 13.1503 | 1.58913/61.14 | 1.257 | S-BAL35 |
| 25 | sphere | -6.774 | 1.8575 | air | 1.257 |  |
| 26 | sphere | infinity | 5.4754 | air | 1.676 |  |
| 27 | sphere | 11.3625 | 1.5759 | 1.49700/81.54 | 1.676 | S-FPL51 |
| 28 | sphere | -7.8432 | 0.2347 | air | 1.676 |  |
| 29 | sphere | infinity | 0.5029 | 1.83400/37.16 | 1.676 | S-LAH60 |
| 30 | sphere | 4.4504 | 3.353 | 1.58913/61.14 | 1.676 | S-BAL35 |
| 31 | sphere | -6.774 | 2.0788 | air | 1.676 |  |
| 32 | sphere | infinity | 1.0059 | 1.76819/71.70 | 1.509 | C2, plane-parallel plate |
| 33 | sphere | infinity | 3.5206 | air | 1.509 |  |
| 34 | ideal lens | infinity | 8.1279 | air | 1.024 | focal length 7.9299 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray, magnitude | 38.45 deg | 1.023 | mm | 0.0205 | printed | data of Example 10 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Aperture: the radius of the stop, 1.232 mm, is printed in the table (column ER). The printed
  numerical aperture of 0.1259 at the first inner image gives 1.23 mm in the paraxial calculation.
- The table was read by an AI from the text of the patent and traced before it was taken.
