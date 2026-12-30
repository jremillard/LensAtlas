# Eyepiece of a head-mounted display, prism with a diffractive plate, 40 degrees wide, example 1

- lens: US5790312A/example-1
- source: US5790312A
- example: Example 1, in text.md
- type: eyepiece for a head-mounted display, freeform prism
- elements: 2
- surfaces: sphere, even asphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 27.715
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
| 1 | sphere | infinity | 24.298 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -71.17939, x: -64.5987 | 10.0257975 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -77.51231, x: -59.7149 | -26.9649708 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -71.17939, x: -64.5987 | -7.7778595 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -52.225998, x: -39.65538 | -2.2704077 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0.25 | 1.5163 / 64.1 | surface 6 in the patent |
| 12 | sphere | infinity | 0 | 1001 / -3.45 | diffractive pattern as a thin layer of index 1001, surface 7 in the patent |
| 13 | even asphere | -244948.903275 | 5.4322255 | air | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -5.906410E-09 | 5.245670E-11 | 9.148180E-14 | -9.072500E-16 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 1.890940E-06 | 5.021570E-16 | -2.794870E-14 | -1.098790E-16 | -0.164076 | 53.3506 | 0.031156 | -0.572366 |
| 5 | 0 | 0 | -8.693300E-13 | 2.333970E-11 | -9.391320E-14 | -2.698910E-16 | -341.629 | 1.99872 | 0.538375 | -0.017896 |
| 7 | 0 | 0 | 1.890940E-06 | 5.021570E-16 | -2.794870E-14 | -1.098790E-16 | -0.164076 | 53.3506 | 0.031156 | -0.572366 |
| 9 | 0 | 0 | 2.904840E-05 | -8.756230E-08 | 1.444960E-10 | -7.793020E-14 | -0.787876 | -0.42432 | -0.261606 | -0.191974 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 43.462 | -21.63 | 0 | 0 | decenter first |
| 4 | 0 | -34.9044694 | 31.92 | 0 | 0 | decenter first |
| 6 | 0 | 24.3254794 | -31.92 | 0 | 0 | decenter first |
| 8 | 0 | -12.3603652 | -56.56 | 0 | 0 | decenter first |
| 10 | 0 | -18.5064272 | 28.4 | 0 | 0 | decenter first |
| 14 | 0 | -0.4080309 | 10.63 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_y | focal length in the section of the fold | y direction, near the middle ray | 27.715 | mm | 0.03 | printed | table of focal lengths after the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the image for all fields with the printed pupil. They meet within
  0.013 to 0.041 mm (rms diameter).
- The patent traces from the eye to the display, with the picture 1 m away from the eye. In the
  table this distance has a minus sign ("-1 m"). With light that comes together 1 m behind the
  pupil all fields are sharp, with light from an object 1 m in front they are blurred by 0.15 mm
  more. So the distance is entered as -1000.
- The diffractive pattern is printed the way of W. C. Sweatt: a very thin layer with the index
  1001 and the Abbe number -3.45, one side curved and the other flat. It bends light like the real
  pattern.
- Focal length: the printed one is that of the plane of the drawing (y). In the other direction
  rays give 27.9 mm.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
