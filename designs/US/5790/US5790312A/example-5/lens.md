# Eyepiece of a head-mounted display, prism with a diffractive plate, 30 degrees wide, example 5

- lens: US5790312A/example-5
- source: US5790312A
- example: Example 5, in text.md
- type: eyepiece for a head-mounted display, freeform prism
- elements: 2
- surfaces: sphere, even asphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 36.201
- half_field_deg: 18.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece by Olympus for a display worn on the head, traced from the eye to the small display.
The light enters a prism, is reflected inside four times and leaves to the display. The curved
faces have different radii in the two directions. A thin plate with a diffractive pattern between
the prism and the display takes away most of the color error of the prism.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y and Z from the pupil and its tilt in the plane
  of the drawing, counterclockwise. The shifts, tilts and distances here were calculated from
  these numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.25), (0, -11.25), (15, 0), (15, 11.25),
  (15, -11.25).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.36 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -292.331787, x: -64.4705 | 45.1467699 | 1.5163 / 64.1 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -1501.496515, x: -102.59918 | -26.1912588 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -292.331787, x: -64.4705 | -3.9402048 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -119.796883, x: -49.36833 | -12.1297151 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | anamorphic asphere | y: -292.331787, x: -64.4705 | -3.9402048 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | anamorphic asphere | y: -119.796883, x: -49.36833 | -1.7287263 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 1 | 1.5163 / 64.1 | surface 8 in the patent |
| 16 | sphere | infinity | 0 | 1001 / -3.45 | diffractive pattern as a thin layer of index 1001, surface 9 in the patent |
| 17 | even asphere | -43047.588167 | 6.719524 | air | surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 17 | 0 | 4.362990E-09 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 4.010200E-07 | 0 | 0 | 0 | -0.693944 | 0 | 0 | 0 |
| 5 | 0 | 0 | -8.704530E-08 | 0 | 0 | 0 | -0.04214 | 0 | 0 | 0 |
| 7 | 0 | 0 | 4.010200E-07 | 0 | 0 | 0 | -0.693944 | 0 | 0 | 0 |
| 9 | 0 | 0 | 9.461530E-07 | 0 | 0 | 0 | -0.548848 | 0 | 0 | 0 |
| 11 | 0 | 0 | 4.010200E-07 | 0 | 0 | 0 | -0.693944 | 0 | 0 | 0 |
| 13 | 0 | 0 | 9.461530E-07 | 0 | 0 | 0 | -0.548848 | 0 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 33.943 | -7.7 | 0 | 0 | decenter first |
| 4 | 0 | 54.7122863 | 17.86 | 0 | 0 | decenter first |
| 6 | 0 | -65.9217951 | -17.86 | 0 | 0 | decenter first |
| 8 | 0 | 30.0428231 | -31.07 | 0 | 0 | decenter first |
| 10 | 0 | -27.7662826 | 31.07 | 0 | 0 | decenter first |
| 12 | 0 | 30.0428231 | -31.07 | 0 | 0 | decenter first |
| 14 | 0 | -27.5470272 | 8.18 | 0 | 0 | decenter first |
| 18 | 0 | 3.8853188 | 3.47 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_y | focal length in the section of the fold | y direction, near the middle ray | 36.201 | mm | 0.03 | printed | table of focal lengths after the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the image for all fields with the printed pupil. They meet within
  0.012 to 0.046 mm (rms diameter).
- The patent traces from the eye to the display, with the picture 1 m away from the eye. In the
  table this distance has a minus sign ("-1 m"). With light that comes together 1 m behind the
  pupil all fields are sharp, with light from an object 1 m in front they are blurred by 0.15 mm
  more. So the distance is entered as -1000.
- The diffractive pattern is printed the way of W. C. Sweatt: a very thin layer with the index
  1001 and the Abbe number -3.45, one side curved and the other flat. It bends light like the real
  pattern.
- Focal length: the printed one is that of the plane of the drawing (y). In the other direction
  rays give 36.4 mm.
- Rows 5 and 7 of the table are the same face of the prism, but row 5 has the radii R_x and R_y
  exchanged. Row 7 is right: with it all fields are sharp.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
