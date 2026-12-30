# Zoom lens of one free-form prism and two mirrors that change shape, wide end, example A

- lens: US6618209B2/example-a-wide
- source: US6618209B2
- example: example A, in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 5.8
- f_number: 4.6
- half_field_deg: 22.6
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for digital cameras by Olympus with no moving part. A free-form prism of plastic
stands between two thin mirrors. Voltages bend them: at the wide end the first is flat and the
second is curved, at the telephoto end it is the other way round. The light crosses the prism
three times. This file has the lens at the wide end.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and a tilt in the axes of surface 1. The
  shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are taken as those of the d line (587.56 nm). The patent does not name the
  line.

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter 1.26.
- Fields, field angle in deg as (x, y): (0, 0), (0, 14), (0, -14), (18.4, 0), (18.4, 14), (18.4,
  -14).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 23, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.33 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 2.6066971 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 1.0218506 | air | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | -1.0440013 | mirror | stop, mirror that changes its shape, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -3.0514563 | 1.5254 / 56.2 | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -1.3694838 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 1.3629303 | mirror | mirror that changes its shape, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 1.4988851 | 1.5254 / 56.2 | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 1.4982419 | air | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | 0.9992496 | 1.5163 / 64.1 | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | 0.2570918 | air | surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.067765 | -0.077519 | -0.077519 | -0.06881 | 0.051461 | -0.06881 | -0.04197 |
| x^0 y^2 | -0.062321 | -0.06059 | -0.06059 | -0.056218 | 0.037863 | -0.056218 | -0.070058 |
| x^2 y^1 | -0.022954 | -0.0059666 | -0.0059666 | 0.0010316 | -0.0030012 | 0.0010316 | -0.015784 |
| x^0 y^3 | -0.019491 | -0.0026208 | -0.0026208 | -4.592400E-04 | -6.439000E-04 | -4.592400E-04 | -0.016308 |
| x^4 y^0 | -0.0031101 | -7.451100E-04 | -7.451100E-04 | -0.0030583 | 0.001879 | -0.0030583 | -0.0028968 |
| x^2 y^2 | -0.0065957 | -4.590900E-04 | -4.590900E-04 | -5.766300E-04 | 0.0025101 | -5.766300E-04 | 0.0044919 |
| x^0 y^4 | -0.0029764 | -4.261700E-05 | -4.261700E-05 | 8.838600E-04 | 6.366500E-04 | 8.838600E-04 | -0.0011667 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -0.03 | -1.73 | 0 | 0 | decenter first |
| 4 | 0 | -0.148763 | -17.7 | 0 | 0 | decenter first |
| 6 | 0 | -0.5301144 | 2.5 | 0 | 0 | decenter first |
| 8 | 0 | 0.4850374 | -2.5 | 0 | 0 | decenter first |
| 10 | 0 | -2.8788738 | 10.95 | 0 | 0 | decenter first |
| 12 | 0 | -0.7765398 | 0.48 | 0 | 0 | decenter first |
| 14 | 0 | 0.7879854 | -0.48 | 0 | 0 | decenter first |
| 16 | 0 | -0.7290017 | 42.99 | 0 | 0 | decenter first |
| 18 | 0 | -1.190702 | -20.58 | 0 | 0 | decenter first |
| 20 | 0 | 0.0005725 | 0 | 0 | 0 | decenter first |
| 22 | 0 | 0.0019486 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the printed image plane to the place where rays close to the axis meet, mean of x and y | middle of the picture | 0 | mm | 0.041 | printed | image plane of the table of example A in text.md |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The spots are 28 um rms in the middle, up to 112 um at the middle of the sides of the picture
  and up to 102 um in its corners, for the full pupil. The rays close to the axis meet +0.028 mm
  from the image plane.
- Calculated focal length 6.995 mm in x and 6.165 mm in y, printed 5.8 mm. The difference is not
  explained by a single misprint, and the picture is sharp, so the numbers stay as printed.
- The middle ray lands 0.86 mm beside the printed middle of the image plane.
- Entrance pupil diameter: focal length divided by F-number.
- The mirrors change their shapes. A lens file has room for one shape, so every shape that is used
  has a file of its own: example-a-wide, example-a-tele. They are the same lens.
- The coefficients C4, C6, C8, C10, C11, C13, C15, C17, C19, C21 belong to x², y², x² y, y³, x⁴,
  x² y², y⁴, x⁴ y, x² y³, y⁵.
- A positive tilt of the patent turns the z axis towards +y; the sign is reversed here.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
