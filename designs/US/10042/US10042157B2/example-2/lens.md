# Eyepiece for an electronic viewfinder, 3 elements, 24.59 mm

- lens: US10042157B2/example-2
- source: US10042157B2
- example: Example 2, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 24.59
- half_field_deg: 13.65
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for an electronic viewfinder by Nikon from the patent "Eyepiece optical system, optical
apparatus and method for manufacturing eyepiece optical system". It has 3 elements with 2 aspheric
surfaces. The focal length is 24.59 mm, with a half field of 13.65 degrees.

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
- Half field: 13.65 degrees.
- Image plane: the display, at the printed distance (the last thickness).

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 18 | air | stop |
| 2 | 78.20808 | 2 | 1.49108 / 57.08 |  |
| 3 | -145.24769 | 2.7 | air |  |
| 4 | 12.00675 | 6.4 | 1.52444 / 56.21 | asphere |
| 5 | -25.04543 | 0.8 | air |  |
| 6 | -111.39414 | 3.8 | 1.6355 / 23.89 |  |
| 7 | 15.28582 | 12.8 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -1.13459 | 7.0616E-05 | -8.0397E-08 | -2.671E-09 |
| 7 | -2.60623 | 3.8025E-04 | 1.5854E-06 | 9.5068E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.59 | mm | 0.0984 | printed | lens table in text.md |
| image | distance of the display from the last surface | light from the object distance given above | 12.8 | mm | 0.09 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the display to the eye. Here the lens is turned round and the
  light goes from the eye to the display, as is usual for calculating eyepieces, so the display is
  the picture. Radii and aspheric terms have the other sign. Surface n here is surface 8 - n of the
  patent counted from the display.
- Set for an eye that looks at a picture 1 m away (-1 dioptre), so the light from the eye runs
  together toward a point in front of the eye at that distance: a negative object distance is a
  point on the side of the lens.
- The stop is the pupil of the eye.
- The patent prints ω = 27.3 degrees and calls it the half angle of view. Rays at this angle miss
  the lens surfaces; with half of it the picture is sharp and as large as the usual small display.
  So it is taken as the full angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
