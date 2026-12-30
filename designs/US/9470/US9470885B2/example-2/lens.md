# Eyepiece for an electronic viewfinder, 4 elements, 24.59 mm

- lens: US9470885B2/example-2
- source: US9470885B2
- example: Example 2, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 24.59
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for an electronic viewfinder by Nikon from the patent "Eyepiece optical system and
optical apparatus". It has 4 elements with 3 aspheric surfaces. The focal length is 24.59 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic constant as K where 1+K stands in the usual formula (1 is a sphere).
  Here 1 is subtracted.

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: not given in the text. Use 4. No expected value depends on it.
- Field: not given in the text.
- Image plane: the display, at the printed distance (the last thickness).

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15 | air | stop |
| 2 | -125 | 1 | 1.49108 / 57.57 |  |
| 3 | -125 | 1.5 | air |  |
| 4 | 11.57101 | 3 | 1.49108 / 57.57 | asphere |
| 5 | 95.39091 | 1.5 | air |  |
| 6 | -203.88888 | 1.5 | 1.58518 / 30.24 |  |
| 7 | 10.86467 | 1 | air | asphere |
| 8 | 14.09265 | 4.5 | 1.49108 / 57.57 |  |
| 9 | -18.46305 | 18.5 | air | asphere |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 4 | -0.4966 | 0 |
| 7 | 0 | -6.5762E-07 |
| 9 | -2.7818 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.59 | mm | 0.2459 | printed | lens table in text.md |
| image | distance of the display from the last surface | light from the object distance given above | 18.5 | mm | 0.091 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the display to the eye. Here the lens is turned round and the
  light goes from the eye to the display, as is usual for calculating eyepieces, so the display is
  the picture. Radii and aspheric terms have the other sign. Surface n here is surface 10 - n of the
  patent counted from the display.
- Set for an eye that looks at a picture 1 m away (-1 dioptre), so the light from the eye runs
  together toward a point in front of the eye at that distance: a negative object distance is a
  point on the side of the lens.
- The stop is the pupil of the eye.
- A thin lens of nearly no power in front of the eye keeps dust out; its bent faces send reflections
  out of the way.
- The table was read by an AI from the text of the patent and traced before it was taken.
