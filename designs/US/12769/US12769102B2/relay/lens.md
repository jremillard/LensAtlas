# Mirror relay lens, 1:1, for a short projector

- lens: US12769102B2/relay
- source: US12769102B2
- example: Surface number in text.md
- type: relay lens, catadioptric
- elements: 4
- surfaces: sphere, even asphere, conic, mirror
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Relay lens that carries a picture to a second place in the same size. By SEIKO EPSON CORPORATION,
from the patent "Relay system, projection system, and projector". The light goes through a lens,
into a thick lens whose rear side is a mirror, and back through a second lens of the same shape. The
first picture is turned around exactly, so its sideways color and distortion cancel. It is part of a
projector: the display makes the first picture through another lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The light stays behind a mirror in the material it came from.

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 7.
- Aperture: 52 mm diameter at the stop.
- Field: object heights up to 7.547.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3 | air | glass block |
| 2 | sphere | infinity | 25 | 1.5168 / 64.17 | glass block, rear side |
| 3 | sphere | infinity | 8.82 | air |  |
| 4 | even asphere | 75.20938 | 25 | 1.5094 / 56.47 | lens 71a |
| 5 | even asphere | -86.4008 | 62.953784 | air | lens 71a, rear side |
| 6 | conic | -107.9892 | 9.557316 | 1.5094 / 56.47 | front face of the rear mirror 72 |
| 7 | even asphere | -135.20655 | -9.557316 | mirror | mirror face of the rear mirror 72, stop |
| 8 | conic | -107.9892 | -62.953784 | air | front face again |
| 9 | even asphere | -86.4008 | -25 | 1.5094 / 56.47 | lens 71b |
| 10 | even asphere | 75.20938 | -2.441341 | air | lens 71b, rear side |
| 11 | sphere | infinity | -30 | 1.7174 / 29.5 | glass block |
| 12 | sphere | infinity | -8.3051 | air |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.019789E-06 | 1.443295E-10 | -7.137023E-15 | -3.472316E-18 |
| 5 | 0 | 4.015744E-07 | -2.351044E-11 | 3.063089E-14 | -4.551714E-18 |
| 6 | 1.59961 | 0 | 0 | 0 | 0 |
| 7 | 0 | -8.511161E-09 | -3.574313E-12 | 7.006635E-15 | -3.002244E-18 |
| 8 | 1.59961 | 0 | 0 | 0 | 0 |
| 9 | 0 | 4.015744E-07 | -2.351044E-11 | 3.063089E-14 | -4.551714E-18 |
| 10 | 0 | -1.019789E-06 | 1.443295E-10 | -7.137023E-15 | -3.472316E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | object at surface 1, the first picture | -1 |  | 0.001 | printed | Surface number in text.md |
| image | distance from the last surface to the image | object at surface 1 | -8.3051 | mm | 0.1 | printed | Surface number in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first picture S1 lies directly at surface 1, the second picture S2 at the last printed
  distance.
- The text says that the picture keeps its size; the calculated magnification is -1.0000.
- Beams with a numerical aperture of 0.3 from object points 0, 3, 5 and 7.5 mm from the axis meet
  within 0.018 mm (rms), with 0.0005 mm of distortion.
- No stop is printed. The mirror is the only surface that the light meets once and where the chief
  rays cross the axis, so it is the stop. Its free radius of 26 is the aperture above.
- The two lenses 71a and 71b are drawn on the same axis here. In the projector the light goes in
  above the axis and comes out below it.
- The table was read by an AI from the text of the patent and traced before it was taken.
