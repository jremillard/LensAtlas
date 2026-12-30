# Eyepiece for an electronic viewfinder, 4 elements, 24.36 mm

- lens: US9753246B2/example-4
- source: US9753246B2
- example: Example 4, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 24.36
- half_field_deg: 13.47
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for an electronic viewfinder by Nikon from the patent "Eyepiece optical system, optical
apparatus and method for manufacturing the eyepiece optical system". It has 4 elements with 2
aspheric surfaces. The focal length is 24.36 mm, with a half field of 13.47 degrees.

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
- Half field: 13.47 degrees.
- Image plane: the display, at the printed distance (the last thickness).

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 18 | air | stop |
| 2 | 15.33151 | 3.2 | 1.4911 / 57.08 |  |
| 3 | 38.01281 | 0.8 | air |  |
| 4 | 14.36226 | 4.2 | 1.5244 / 56.21 | asphere |
| 5 | -68.73187 | 1.9 | air |  |
| 6 | 20 | 1.8 | 1.6355 / 23.89 |  |
| 7 | 5.648 | 3.3 | air | asphere |
| 8 | 10.77978 | 4.2 | 1.5244 / 56.21 |  |
| 9 | 991.21127 | 9.14 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.96654 | -8.2458E-05 | -1.7787E-07 | 0 |
| 7 | -0.68049 | 8.6593E-05 | -1.7091E-06 | 1.4183E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.36 | mm | 0.0974 | printed | lens table in text.md |
| image | distance of the display from the last surface | light from the object distance given above | 9.14 | mm | 0.089 | printed | lens table in text.md |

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
- The patent prints ω = 26.94 degrees and calls it the half angle of view. Rays at this angle miss
  the lens surfaces; with half of it the picture is sharp and as large as the usual small display.
  So it is taken as the full angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
