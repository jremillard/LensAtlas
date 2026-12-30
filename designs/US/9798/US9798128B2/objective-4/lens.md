# Microscope objective with an outside pupil, 2x, 90 mm

- lens: US9798128B2/objective-4
- source: US9798128B2
- example: Objective lens 4, in text.md
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90
- numerical_aperture: 0.1
- wavelength_um: 0.5876
- reading: AI

## Description

A weak microscope objective by Olympus Corporation for two-photon laser scanning microscopes, from
the patent "Scanning microscope". Its pupil lies outside, 50 mm behind the lens, so that a mirror
can stand there and catch the light from the sample.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: 50.7 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: 2 × focal length × numerical aperture.
- Field: not given in the text.
- Image plane: the specimen, 6.05 deep in water, at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.4011 | 6.3 | 1.48749 / 70.23 | patent surface 13 |
| 2 | -121.955 | 0.2 | air | patent surface 12 |
| 3 | 18.5902 | 6.2 | 1.43875 / 94.99 | patent surface 11 |
| 4 | -40.593 | 1.5 | 1.59551 / 39.24 | patent surface 10 |
| 5 | 37.142 | 8.84 | air | patent surface 9 |
| 6 | -37.142 | 7 | 1.58144 / 40.75 | patent surface 8 |
| 7 | 7.801 | 8.5 | air | patent surface 7 |
| 8 | -7.024 | 2 | 1.48749 / 70.23 | patent surface 6 |
| 9 | -11.3866 | 4.3 | 1.6779 / 55.34 | patent surface 5 |
| 10 | -10.5065 | 0.5 | air | patent surface 4 |
| 11 | 21.0497 | 3.5 | 1.51633 / 64.14 | patent surface 3 |
| 12 | infinity | 9 | air | patent surface 2 |
| 13 | infinity | 6.05 | 1.33304 / 55.79 | patent surface 1 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| parfocal | distance from the specimen plane to the mounting plane, all spaces added |  | 60 | mm | 0.02 | printed | text, paragraph 24 |
| f_nominal | focal length for a tube lens of 180 mm, magnification 2 |  | 90 | mm | 0.5 | printed | text, magnification 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints all radii with the sign for the other direction: the shapes that the text
  describes (plano-convex, biconcave, biconvex) and the focal length of 90 mm need them turned
  round. This is done here.
- Stop: the exit pupil lies 54.6 mm behind the mounting plane, and the mounting plane 3.9 mm in
  front of the last lens surface.
- Aperture: the numerical aperture is not printed. NA 0.1 is taken for the drawing; the free
  diameters of the table would allow about 0.13.
- The patent names only the total magnification of 2 with a tube lens; 180 mm is the tube lens of
  Olympus. The paraxial focus lies 5.28 deep in the water, 0.8 mm less than printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
