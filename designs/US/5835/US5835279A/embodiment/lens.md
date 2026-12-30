# Eyepiece for a video helmet, 23 mm, 72 degrees

- lens: US5835279A/embodiment
- source: US5835279A
- example: Embodiment
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.3
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece of three thick plastic lenses for a virtual reality helmet of 1994 or so. It shows a 27
by 20 mm liquid crystal screen 60 degrees wide. The first and last lens have an aspheric face each.
The light meets the screen almost at a right angle. The first surface of the patent is the eye, here
the stop.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 587.6 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 17 in front of surface 1.
- Entrance pupil diameter 7.
- Half field: 35.8 degrees.
- Image plane: the screen touches surface 8.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.039 | 13.0493 | 1.493566 | asphere |
| 2 | -24.5625 | 0.5 | air |  |
| 3 | -58.6633 | 3 | 1.594525 |  |
| 4 | 27.6167 | 1.37234 | air |  |
| 5 | 39.7303 | 9.48924 | 1.493566 |  |
| 6 | -15.7603 | 10.068 | air | asphere |
| 7 | infinity | 1 | 1.524365 | cover glass |

Materials are the index alone. Surfaces 1 to 2 and 5 to 6 are acrylic, 3 to 4 polystyrene, 7 to 8
glass K5.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | -3.9654E-05 | 2.04536E-07 | -7.64518E-10 | 9.72685E-13 |
| 6 | 0 | 8.73131E-05 | 2.25467E-07 | -1.39884E-09 | 5.92222E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.3 | mm | 0.2 | printed | text: "in the order of 23.3 mm" |
| height_1 | height of the chief ray at the screen | tangent of the angle 0.1 of that of the edge | 1.674 | mm | 0.017 | printed | table of the zonal effects |
| height_2 | height of the chief ray at the screen | tangent of the angle 0.3 of that of the edge | 5.035 | mm | 0.05 | printed | table of the zonal effects |
| height_3 | height of the chief ray at the screen | tangent of the angle 0.5 of that of the edge | 8.48 | mm | 0.085 | printed | table of the zonal effects |
| height_4 | height of the chief ray at the screen | tangent of the angle 0.7 of that of the edge | 11.806 | mm | 0.118 | printed | table of the zonal effects |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the eye as surface 1. The numbers are one lower here.
- The table of distances begins with a line for the eye; its lines 2 to 9 belong to surfaces 2 to 9.
- Traced: focal length 23.16 and chief ray heights 1.671, 5.028, 8.46 and 11.77.
- The signs of the heights are left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
