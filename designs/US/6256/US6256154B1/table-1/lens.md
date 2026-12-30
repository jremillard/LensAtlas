# Solid immersion mirror lens for optical discs, one block of glass, NA 1.5

- lens: US6256154B1/table-1
- source: US6256154B1
- example: TABLE 1 (FIG. 1)
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 1
- wavelength_um: 0.65
- reading: AI

## Description

A lens for an optical disc with light spots smaller than the diffraction limit in air. It is one
block of glass. Parallel light enters through a small hollow face. The flat rear face reflects it, a
curved ring-shaped mirror on the front reflects it again, and it meets inside the glass at the rear
face, with a numerical aperture of 1.5. The disc lies so close that the light crosses the gap as an
evanescent wave. By Sony.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 650 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Aperture: numerical aperture 1.5.
- Half field: 1 degrees.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -0.67 | 1.2 | 1.813 |  |
| 2 | sphere | infinity | -1.5 | mirror | ring around the exit window |
| 3 | even asphere | 2.5308 | 1.812138 | mirror | ring around surface 1, silvered |
| 4 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.567612 | 1.13258E-02 | 3.28582E-04 | 2.92915E-05 | 1.13498E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_glass | focal length on the image side, in the glass |  | 0.6456 | mm | 0.004 | printed | TABLE 1 |

## Printed but not compared

- Wavefront error 0.002 waves (rms) on the axis, 0.006 at a half field of 1 degree and 0.04 at 3
  degrees, text (8).

## Notes

- The image lies in the glass, on the rear face.
- The table prints the radius of the curved mirror as negative. The patent changes the sign after a
  reflection. Here the radius is positive because the mirror curves around a point behind it. The
  aspheric terms keep their printed sign: only then do all rays of the numerical aperture 1.5 meet
  in one point, to about 0.01 waves.
- Stop: text (21) puts the entrance pupil on the curved mirror (surface 3) for the calculations.
- The middle of the beam is lost: it falls on the parts of the two mirrors that let the light in and
  out. The patent does not print the diameters of these windows.
- The table was read by an AI from the text of the patent and traced before it was taken.
