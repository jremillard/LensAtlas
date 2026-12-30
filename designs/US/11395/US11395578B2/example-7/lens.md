# Rigid endoscope with relay lenses, 30 elements, 88.8 degrees

- lens: US11395578B2/example-7
- source: US11395578B2
- example: Example 7, in text.md
- type: endoscope with relay lenses
- elements: 30
- surfaces: sphere, even asphere, ideal lens
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.058
- half_field_deg: 44.4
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

- Object at a distance of 16.8227 from surface 1.
- Stop: surface 42.
- Aperture: 2.160 mm diameter at the stop.
- Half field: 44.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.2355 | 1.76900/64.15 | 1.178 | C1, plane-parallel plate |
| 2 | sphere | infinity | 0.0673 | air | 1.178 |  |
| 3 | even asphere | 2.0162 | 0.3622 | 1.66672/48.32 | 0.858 | S-BAH11, asphere |
| 4 | even asphere | 0.3233 | 0.5265 | air | 0.538 | asphere |
| 5 | sphere | infinity | 1.7664 | 1.80610/40.95 | 1.228 | S-LAH53, plane-parallel plate |
| 6 | sphere | infinity | 3.6679 | 1.80625/40.91 | 1.228 | L-LAH53 |
| 7 | even asphere | -2.1804 | 0.2267 | air | 1.228 | asphere |
| 8 | sphere | 11.8764 | 1.1219 | 1.43875/94.66 | 1.228 | S-FPL55 |
| 9 | sphere | -1.8882 | 0.3996 | 1.58144/40.75 | 1.228 | S-TIL25 |
| 10 | sphere | -3.7315 | 0.2883 | air | 1.228 |  |
| 11 | sphere | 47.7595 | 1.0444 | 1.85478/24.80 | 1.228 | S-NBH56 |
| 12 | sphere | 2.1407 | 4.9142 | 1.43875/94.66 | 1.228 | S-FPL55 |
| 13 | sphere | -3.8938 | 1.512 | air | 1.228 |  |
| 14 | sphere | infinity | 1.7428 | air | 1.346 |  |
| 15 | sphere | 6.07 | 10.9751 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 16 | sphere | infinity | 0.3196 | air | 1.262 |  |
| 17 | even asphere | 6.4916 | 1.8841 | 1.43875/94.66 | 1.262 | S-FPL55, asphere |
| 18 | sphere | -3.5708 | 0.6729 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 19 | sphere | -6.2688 | 1.6822 | air | 1.262 |  |
| 20 | sphere | 6.2688 | 0.6729 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 21 | sphere | 3.5708 | 1.8841 | 1.43875/94.66 | 1.262 | S-FPL55 |
| 22 | even asphere | -6.4916 | 0.3196 | air | 1.262 | asphere |
| 23 | sphere | infinity | 10.9751 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 24 | sphere | -6.07 | 1.7428 | air | 1.262 |  |
| 25 | sphere | infinity | 1.7428 | air | 1.346 |  |
| 26 | sphere | 6.07 | 10.9751 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 27 | sphere | infinity | 0.3196 | air | 1.262 |  |
| 28 | even asphere | 6.4916 | 1.8841 | 1.43875/94.66 | 1.262 | S-FPL55, asphere |
| 29 | sphere | -3.5708 | 0.6729 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 30 | sphere | -6.2688 | 1.6822 | air | 1.262 |  |
| 31 | sphere | 6.2688 | 0.6729 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 32 | sphere | 3.5708 | 1.8841 | 1.43875/94.66 | 1.262 | S-FPL55 |
| 33 | even asphere | -6.4916 | 0.3196 | air | 1.262 | asphere |
| 34 | sphere | infinity | 10.9751 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 35 | sphere | -6.07 | 1.7428 | air | 1.262 |  |
| 36 | sphere | infinity | 1.7428 | air | 1.346 |  |
| 37 | sphere | 6.07 | 10.9751 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 38 | sphere | infinity | 0.3196 | air | 1.262 |  |
| 39 | even asphere | 6.4916 | 1.8841 | 1.43875/94.66 | 1.262 | S-FPL55, asphere |
| 40 | sphere | -3.5708 | 0.6729 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 41 | sphere | -6.2688 | 0.8411 | air | 1.262 |  |
| 42 | sphere | infinity | 0.8411 | air | 1.080 | stop |
| 43 | sphere | 6.2688 | 0.6729 | 1.75500/52.32 | 1.262 | S-YGH51 |
| 44 | sphere | 3.5708 | 1.8841 | 1.43875/94.66 | 1.262 | S-FPL55 |
| 45 | even asphere | -6.4916 | 0.3196 | air | 1.262 | asphere |
| 46 | sphere | infinity | 10.9751 | 1.58913/61.14 | 1.262 | S-BAL35 |
| 47 | sphere | -6.07 | 1.7428 | air | 1.262 |  |
| 48 | sphere | infinity | 5.4943 | air | 1.682 |  |
| 49 | sphere | 11.4018 | 1.5813 | 1.49700/81.54 | 1.682 | S-FPL51 |
| 50 | sphere | -7.8703 | 0.2355 | air | 1.682 |  |
| 51 | sphere | infinity | 0.5047 | 1.83400/37.16 | 1.682 | S-LAH60 |
| 52 | sphere | 4.4658 | 3.3645 | 1.58913/61.14 | 1.682 | S-BAL35 |
| 53 | sphere | -6.7974 | 2.086 | air | 1.682 |  |
| 54 | sphere | infinity | 1.0094 | 1.76819/71.70 | 1.514 | C2, plane-parallel plate |
| 55 | sphere | infinity | 3.5328 | air | 1.514 |  |
| 56 | ideal lens | infinity | 8.1561 | air | 1.024 | focal length 7.959 |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | -1.3693 | -1.1888E-01 | 3.3289E-02 |
| 4 | -0.8584 | 2.8527E-01 | -8.4177E-01 |
| 7 | -0.3311 | 6.0438E-03 | 0 |
| 17 | 1.699 | -1.787E-03 | 0 |
| 22 | 1.699 | 1.787E-03 | 0 |
| 28 | 1.699 | -1.787E-03 | 0 |
| 33 | 1.699 | 1.787E-03 | 0 |
| 39 | 1.699 | -1.787E-03 | 0 |
| 45 | 1.699 | 1.787E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray, magnitude | 44.4 deg | 1.022 | mm | 0.0204 | printed | data of Example 7 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Aperture: the radius of the stop, 1.08 mm, is printed in the table (column ER). The printed
  numerical aperture of 0.1258 at the first inner image gives 1.08 mm in the paraxial calculation.
- The table was read by an AI from the text of the patent and traced before it was taken.
