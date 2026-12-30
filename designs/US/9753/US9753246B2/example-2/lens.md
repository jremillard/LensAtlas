# Eyepiece for an electronic viewfinder, 3 elements, 24.4 mm

- lens: US9753246B2/example-2
- source: US9753246B2
- example: Example 2, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 24.4
- half_field_deg: 13.47
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for an electronic viewfinder by Nikon from the patent "Eyepiece optical system, optical
apparatus and method for manufacturing the eyepiece optical system". It has 3 elements with 3
aspheric surfaces. The focal length is 24.4 mm, with a half field of 13.47 degrees.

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
| 2 | 12.24699 | 7 | 1.4911 / 57.08 | asphere |
| 3 | -18.02172 | 1.7 | air | asphere |
| 4 | 21.43005 | 2.7 | 1.6355 / 23.89 |  |
| 5 | 5.75284 | 4.3 | air | asphere |
| 6 | 11.2121 | 2.65 | 1.5346 / 57.27 |  |
| 7 | 94.80035 | 9.24 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.97987 | -8.5438E-05 | 1.1291E-06 | 2.1903E-08 |
| 3 | -1.15745 | 8.1806E-05 | -3.0864E-07 | 1.3999E-08 |
| 5 | -0.79227 | 6.8843E-05 | 1.4503E-07 | -3.5447E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.4 | mm | 0.0976 | printed | lens table in text.md |
| image | distance of the display from the last surface | light from the object distance given above | 9.24 | mm | 0.089 | printed | lens table in text.md |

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
- The patent prints ω = 26.94 degrees and calls it the half angle of view. Rays at this angle miss
  the lens surfaces; with half of it the picture is sharp and as large as the usual small display.
  So it is taken as the full angle.
- With the printed terms the picture is blurred toward its edge (0.4 mm at 13.5 degrees), while the
  other examples stay within 0.01 mm. A8 of the lens surface next to the eye, printed as
  -0.21903E-07, is probably a misprint: about +0.3E-08 would make the edge sharp. The right number
  is not known, so the printed one is kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
