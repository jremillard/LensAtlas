# Infrared sensor that sees the whole horizon at once through a germanium dome

- lens: US7038789B1/table-1
- source: US7038789B1
- example: TABLE 1
- type: infrared sensor
- elements: 14
- surfaces: sphere, conic, mirror, tilted and decentered
- materials: germanium, zinc selenide; index at one wavelength
- configurations: 1
- object: infinity
- wavelength_um: 10.6
- reading: AI

## Description

A sensor that watches for clouds of poisonous gas all around it. Heat light between 8 and 12 um
comes through a half ball of germanium from every side, 37 to 70 degrees away from the axis. A
curved mirror (hyperboloid) and a second mirror make it go along the axis. Two more mirrors make
the beam parallel. It then passes two tilted polarizer plates and three plates that turn the
polarization very fast (photoelastic modulators), and two close pairs of zinc selenide and
germanium focus it on a detector of only 50 x 50 cells. By the US Army, from the patent for a
panoramic infrared sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The table of the patent has the same form: curvatures (1/mm), thicknesses and two pairs of
  coordinate breaks of 67.4 degrees around the polarizer plates. This is the angle at which zinc
  selenide does not reflect one polarization (Brewster angle).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Rays are aimed at the middle of the stop.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- The indices are those of germanium (4.0027) and zinc selenide (2.4028) at 10.6 um, the test
  wavelength of the patent. The patent only names the materials.

## System

- Object at infinity.
- Stop: surface 6.
- Aperture: 4.28388 mm diameter at the stop.
- Fields, field angle in deg as (x, y): (0, 37), (0, 44), (0, 51), (0, 58), (0, 65), (0, 70).
- Wavelengths: 10.6 um. The main one is 10.6 um.
- Image: surface 36, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -181.41369 | air | reference plane, surface 1 in the patent |
| 2 | sphere | 181.4882033 | 9.525 | 4.0027 | dome, germanium, surface 2 in the patent |
| 3 | sphere | 172.1170396 | 141.983 | air | dome, surface 3 in the patent |
| 4 | conic | 65.3167864 | -132.696 | mirror | first mirror, looks at the whole horizon, surface 4 in the patent |
| 5 | conic | 662.2516556 | 132.696 | mirror | second mirror, surface 5 in the patent |
| 6 | sphere | infinity | 0 | air | stop, surface 6 in the patent |
| 7 | sphere | infinity | 45.22374 | air | reference plane, surface 7 in the patent |
| 8 | sphere | infinity | 44.26241 | air | hole of the third mirror, surface 8 in the patent |
| 9 | sphere | -70.0280112 | -43.26241 | mirror | third mirror, surface 9 in the patent |
| 10 | sphere | -28.4738041 | 43.26241 | mirror | fourth mirror, surface 10 in the patent |
| 11 | sphere | infinity | 20 | air | reference plane, surface 11 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 3.048 | 2.4028 | Polarizer Plate 1 Front, zinc selenide, surface 13 in the patent |
| 14 | sphere | infinity | 0 | air | Polarizer Plate 1 Back, surface 14 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | 20 | air | reference plane, surface 16 in the patent |
| 17 | sphere | infinity | 15.875 | 2.4028 | photoelastic modulator 1 Front, zinc selenide, surface 17 in the patent |
| 18 | sphere | infinity | 2 | air | photoelastic modulator 1 Back, surface 18 in the patent |
| 19 | sphere | infinity | 15.875 | 2.4028 | photoelastic modulator 2 Front, zinc selenide, surface 19 in the patent |
| 20 | sphere | infinity | 2 | air | photoelastic modulator 2 Back, surface 20 in the patent |
| 21 | sphere | infinity | 15.875 | 2.4028 | photoelastic modulator 3 Front, zinc selenide, surface 21 in the patent |
| 22 | sphere | infinity | 35 | air | photoelastic modulator 3 Back, surface 22 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | sphere | infinity | 3.048 | 2.4028 | Polarizer Plate 2 Front, zinc selenide, surface 24 in the patent |
| 25 | sphere | infinity | 0 | air | Polarizer Plate 2 Back, surface 25 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | infinity | 34.99967 | air | reference plane, surface 27 in the patent |
| 28 | sphere | -418.4100418 | 9.999936 | 2.4028 | Doublet A Lens 1 Front, zinc selenide, surface 28 in the patent |
| 29 | sphere | -304.8780488 | 0 | air | Doublet A Lens 1 Back, surface 29 in the patent |
| 30 | sphere | -304.8780488 | 10.16871 | 4.0027 | Doublet A Lens 2 Front, germanium, surface 30 in the patent |
| 31 | sphere | -198.8071571 | 278.04422 | air | Doublet A Lens 2 Back, surface 31 in the patent |
| 32 | sphere | 42.8816467 | 24.81841 | 2.4028 | Doublet B Lens 3 Front, zinc selenide, surface 32 in the patent |
| 33 | sphere | 16.1576991 | 0 | air | Doublet B Lens 3 Back, surface 33 in the patent |
| 34 | sphere | 16.1576991 | 25.39288 | 4.0027 | Doublet B Lens 4 Front, germanium, surface 34 in the patent |
| 35 | sphere | infinity | 0.00417 | air | Doublet B Lens 4 Back, surface 35 in the patent |
| 36 | sphere | infinity |  |  | Image Space FPA, image |

Materials are the index at 10.6 um.

| surface | K | A4 |
|---|---|---|
| 4 | -1.40184 | 0 |
| 5 | -15.7006 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 12 | 0 | 0 | 67.4 | 0 | 0 | decenter first |
| 15 | 0 | 0 | -67.4 | 0 | 0 | decenter first |
| 23 | 0 | 0 | 67.4 | 0 | 0 | decenter first |
| 26 | 0 | 0 | -67.4 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_height | distance of the image from the axis | field (0, 70), middle of the stop | 0.46537 | mm | 0.121 | printed | TABLE 1, half diameter of surface 36 |

## Printed but not compared

- Pupil shifts and compressions of TABLE 2: how they are meant is not clear for a stop inside the
  system.
- Contrast (MTF) of the tolerance analysis: only described.

## Notes

- The curvatures are printed with five digits after the point (for example 0.00151 per mm). The
  radii here are one divided by them.
- Blur (rms diameter) at the fields 37, 44, 51, 58, 65 and 70 degrees: 19, 17, 16, 13, 11, 8 um
  with half of the stop diameter. With the full stop 7, 8, 8, 10, 12, 12 of 50 rays do not leave
  the last germanium lens, because they hit its flat back too steeply. The patent compresses the
  pupil for these fields, see TABLE 2 in text.md.
- The printed half diameter of the image, 0.46537 mm, belongs to a field of about 58 degrees in
  this trace. At 70 degrees the image is 0.559 mm from the axis. The half diameters of the mirrors
  do not agree well either (81.0 mm printed for the first mirror, 44.3 mm needed here), so they
  may have been taken over from another state of the design.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
