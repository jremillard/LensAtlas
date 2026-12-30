# Eyepiece of a head-mounted display, prism with a diffractive plate, 40 degrees wide, example 2

- lens: US5790312A/example-2
- source: US5790312A
- example: Example 2, in text.md
- type: eyepiece for a head-mounted display, freeform prism
- elements: 2
- surfaces: sphere, even asphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- half_field_deg: 24.3
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece by Olympus for a display worn on the head, traced from the eye to the small display.
The light enters a prism, is reflected inside two times and leaves to the display. The curved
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 15), (0, -15), (20, 0), (20, 15), (20, -15).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23.485 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -79.38031, x: -80.18493 | 8.9716291 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -80.7089, x: -61.92076 | -27.8075481 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -79.38031, x: -80.18493 | -7.139325 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -42.27641, x: -89.13397 | 1.0291935 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0.25 | 1.5163 / 64.1 | surface 6 in the patent |
| 12 | sphere | infinity | 0 | 1001 / -3.45 | diffractive pattern as a thin layer of index 1001, surface 7 in the patent |
| 13 | even asphere | -259967.754835 | 4.6633139 | air | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 2.955130E-08 | -2.701620E-11 | 2.238600E-13 | -3.287510E-16 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 1.469560E-06 | 5.495790E-16 | -2.584660E-14 | -7.322600E-16 | -0.147439 | 55.8266 | 0.0125 | -0.775575 |
| 5 | 0 | 0 | 3.799500E-12 | 5.871130E-11 | -5.775260E-14 | -1.079060E-15 | -151.584 | 1.82684 | 0.952204 | -0.242091 |
| 7 | 0 | 0 | 1.469560E-06 | 5.495790E-16 | -2.584660E-14 | -7.322600E-16 | -0.147439 | 55.8266 | 0.0125 | -0.775575 |
| 9 | 0 | 0 | 3.627490E-08 | -1.234330E-08 | 0 | 0 | -14.5447 | 0.08867 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 41.448 | -21.53 | 0 | 0 | decenter first |
| 4 | 0 | -36.7378467 | 33.61 | 0 | 0 | decenter first |
| 6 | 0 | 25.6300562 | -33.61 | 0 | 0 | decenter first |
| 8 | 0 | -12.3087901 | -64.81 | 0 | 0 | decenter first |
| 10 | 0 | -13.849548 | 42.3 | 0 | 0 | decenter first |
| 14 | 0 | -5.5498579 | 5.06 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the image and the ray through the middle of the stop | field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Focal length 27.715 mm: does not fit the table, see the notes.

## Notes

- Check: rays were traced to the image for all fields with the printed pupil. They meet within
  0.008 to 0.026 mm (rms diameter).
- The patent traces from the eye to the display, with the picture 1 m away from the eye. In the
  table this distance has a minus sign ("-1 m"). With light that comes together 1 m behind the
  pupil all fields are sharp, with light from an object 1 m in front they are blurred by 0.15 mm
  more. So the distance is entered as -1000.
- The diffractive pattern is printed the way of W. C. Sweatt: a very thin layer with the index
  1001 and the Abbe number -3.45, one side curved and the other flat. It bends light like the real
  pattern.
- Focal length: the patent prints 27.715 mm for this example, exactly the value of example 1. Rays
  give 27.1 mm in the plane of the drawing, so the printed one is likely a copy.
- The first and the third row are the same face of the prism, but the coefficient DR has a minus
  sign in the first and none in the third. With the minus sign in both the picture is sharp, with
  plus it is not.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
