# Head-worn display with a relay lens and a free-form mirror, embodiment 5

- lens: US5515122A/embodiment-5
- source: US5515122A
- example: Embodiment 5, in text.md ("Fifth Embodiment")
- type: headset display, freeform mirror
- elements: 9
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- half_field_deg: 12.9
- wavelength_um: 0.58756
- reading: AI

## Description

A display worn on the head, by Canon. A relay lens of six elements makes a small picture of the
display near a concave free-form mirror. The mirror and a plane half mirror send the light to the
eye, which sees a large virtual picture 305 mm away. That picture lies on a curved surface, here a
parabolic surface, so that the pictures of both eyes fit together. The table runs backwards, from
the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y and Z from the pupil of the eye, and an angle in
  the plane of the drawing. The table here starts at the pupil and looks along the line to the
  middle of the virtual picture (y = -33.662, z = -305 in the patent). The shifts, tilts and
  distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent calls K and the coefficients A to Q. Q, a shift of the whole
  mirror by 0.0003 mm or less, is part of the distances here.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -305 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 5), (0, -5), (12, 0), (12, 5), (12, -5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 37, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 101.1985986 | air | stop, pupil of the eye, surface 21 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity | 4.0001072 | 1.5167 / 64.16 | plane half mirror, light passes, surface 19 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | 21.2130136 | air | plane half mirror, light passes, surface 18 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | -95.5592766 | -29.9996461 | mirror | concave free-form mirror, surface 16 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | 33.3760275 | mirror | plane half mirror, light is reflected, surface 15 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | 20.51 | 4.3997324 | 1.7995 / 42.24 | surface 13 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -22.43 | 1.1002385 | 1.6989 / 30.12 | surface 12 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | -911.01 | 9.5996559 | air | surface 11 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | -9.57 | 1.4000577 | 1.8466 / 23.78 | surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | 96.06 | 1.0005159 | air | surface 9 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | -56.66 | 4.1995218 | 1.8348 / 42.72 | surface 8 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | -13.19 | 0.2505687 | air | surface 7 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | 36.49 | 4.9995989 | 1.6967 / 55.52 | surface 6 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | -34.15 | 14.4000377 | air | surface 5 in the patent |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | 37.84 | 2.9995606 | 1.5163 / 64.15 | surface 4 in the patent |
| 30 | coordinate break |  | 0 |  |  |
| 31 | sphere | infinity | 4.4007258 | air | surface 3 in the patent |
| 32 | coordinate break |  | 0 |  |  |
| 33 | sphere | infinity | 0.9995224 | 1.5163 / 64.15 | cover glass, surface 2 in the patent |
| 34 | coordinate break |  | 0 |  |  |
| 35 | sphere | infinity | 5.0007064 | air | cover glass, surface 1 in the patent |
| 36 | coordinate break |  | 0 |  |  |
| 37 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 7 |
|---|---|
| K | -10.15 |
| x^0 y^1 | 0.004308 |
| x^2 y^0 | 3.455000E-04 |
| x^0 y^2 | 3.048000E-04 |
| x^2 y^1 | 1.131000E-06 |
| x^0 y^3 | -3.271000E-06 |
| x^4 y^0 | -1.305000E-06 |
| x^2 y^2 | -2.508000E-06 |
| x^0 y^4 | -1.178000E-06 |
| x^4 y^1 | 1.503000E-09 |
| x^2 y^3 | 2.140000E-10 |
| x^0 y^5 | 3.004000E-09 |
| x^6 y^0 | 3.142000E-10 |
| x^4 y^2 | 8.984000E-10 |
| x^2 y^4 | 7.875000E-10 |
| x^0 y^6 | 2.254000E-10 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -0.4450882 | -44.7480859 | 0 | 0 | decenter first |
| 4 | 0 | -0.0005011 | 0 | 0 | 0 | decenter first |
| 6 | 0 | -21.2128928 | 45 | 0 | 0 | decenter first |
| 8 | 0 | -0.0000855 | -45 | 0 | 0 | decenter first |
| 10 | 0 | 33.3763643 | -45 | 0 | 0 | decenter first |
| 12 | 0 | -0.0001223 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -0.0004988 | 0 | 0 | 0 | decenter first |
| 16 | 0 | 0.0000351 | 0 | 0 | 0 | decenter first |
| 18 | 0 | 0.0007095 | 0 | 0 | 0 | decenter first |
| 20 | 0 | 0.0001299 | 0 | 0 | 0 | decenter first |
| 22 | 0 | -0.0009659 | 0 | 0 | 0 | decenter first |
| 24 | 0 | 0.0005863 | 0 | 0 | 0 | decenter first |
| 26 | 0 | 0.0003074 | 0 | 0 | 0 | decenter first |
| 28 | 0 | -0.000387 | 0 | 0 | 0 | decenter first |
| 30 | 0 | 0.0001616 | 0 | 0 | 0 | decenter first |
| 32 | 0 | -0.0000083 | 0 | 0 | 0 | decenter first |
| 34 | 0 | 0.0000158 | 0 | 0 | 0 | decenter first |
| 36 | 0 | -0.000572 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the pupil meets the display, y from its middle | field (0, 0) | 0 | mm | 0.25 | printed | places of the display and of the virtual picture in the table |

## Printed but not compared

- Size of the display, field and focal length: not printed.
- Power and shape of the virtual picture: only described.

## Notes

- Check: rays through a pupil of 4 mm, aimed at the points of the virtual picture 305 mm in front
  of the eye, were traced back to the display. They meet within 0.005 to 0.031 mm (rms diameter).
- The object distance of -305 is a virtual object: the table runs from the eye to the display, and
  the light runs together towards the virtual picture.
- The formula of the free-form mirror is a picture that is missing in the text. The text only says
  that it has even powers of x and goes up to degree 6. The size of the 17 numbers shows which
  term each one belongs to: A is K, B to E are x⁶, x⁴y², x⁴y, x⁴, F to J are x²y⁴ to x², K to P
  are y⁶ to y, and Q is a constant. With this reading the picture is sharp over the whole field,
  so it was taken.
- The table prints the tilt of the free-form mirror as 6.55 degrees, the same sense as the other
  surfaces. The printed places need the opposite sense: only then does the mirror send the light
  back through the half mirror to the eye. The opposite sense is used.
- The patent does not print the field. The fields here are a choice that all rays pass.
- Surfaces 14, 17, 20 and 22 to 25 of the patent are planes without glass and are left out.
- The number of elements counts the six lenses, the cover glass, the half mirror and the free-form
  mirror.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
