# Eye examination lens with a magnifier, two lenses

- lens: US5805269A/table-4
- source: US5805269A
- example: Table IV, FIG. 4, in text.md
- type: indirect ophthalmoscopy lens
- elements: 2
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

An eye doctor holds this device in front of the patient's eye. The first lens makes a real picture
of the retina in the air or in glass, and a strong last lens, which works like a magnifier, shows it
enlarged to the slit-lamp microscope. The patent wants a strong magnification with the picture still
close to the eye. From the patent "High magnification indirect ophthalmoscopy lens device" by Volk
Optical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent gives one index, without dispersion.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.96 | 12 | 1.491 | surface 2d, acrylic, asphere |
| 2 | -27.29 | 17 | air | surface 3d, asphere |
| 3 | -40 | 17 | 1.491 | surface 4d, acrylic |
| 4 | -14 | -16 | air | surface 5d, asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -1.3456 |
| 2 | -5.76 |
| 4 | -0.77 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | last surface to the virtual image | object at infinity | -16 | mm | 2.5 | printed | text, distance of the image plane from the cornea |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the light from one point of a healthy, relaxed eye leaves the eye as a parallel beam, so
  the object is at infinity.
- The table gives the distance of each surface from the cornea. Surface 1 is 3 mm in front of it.
- The image is virtual: it lies 33 mm from the cornea, inside the device, so the last thickness is
  negative. The patent says "approximately".
- The tolerance of 2.5 mm is wide for that reason.
- The table gives the size of the radius with a plus for convex and a minus for concave. Here the
  usual signs are used.
- The table was read by an AI from the text of the patent and traced before it was taken.
