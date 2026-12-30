# Eyepiece for an electronic viewfinder, 4 elements

- lens: US9454062B2/example-5
- source: US9454062B2
- example: Example 5, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for an electronic viewfinder by Nikon from the patent "Observation optical system,
viewfinder equipped with observation optical system and method for manufacturing observation optical
system". It has 4 elements with 3 aspheric surfaces.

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
- Field: image heights up to 6.3.
- Image plane: the display, at the printed distance (the last thickness).

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 19.5 | air | stop |
| 2 | 12.6623 | 2.8 | 1.5311 / 55.91 | asphere |
| 3 | 27.0537 | 0.6 | air |  |
| 4 | 12.6578 | 3.6 | 1.5311 / 55.91 | asphere |
| 5 | -61.153 | 1.5 | air |  |
| 6 | 319.4041 | 1.1 | 1.58276 / 30.33 |  |
| 7 | 6.1837 | 3.4 | air | asphere |
| 8 | 13.2827 | 3.6 | 1.5311 / 55.91 |  |
| 9 | -49.0892 | 11.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.28631 | -5.1446E-05 | 4.3976E-07 | -5.8471E-09 |
| 4 | -0.8887 | -2.9151E-05 | -1.2134E-06 | 2.2326E-09 |
| 7 | -1.01163 | 2.4916E-04 | -7.61E-07 | -1.3807E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the display from the last surface | light from the object distance given above | 11.5 | mm | 0.093 | printed | lens table in text.md |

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
- The stop is the pupil of the eye. The image heights go up to the half diagonal of the display.
- The patent prints the focal lengths of the three single lenses: 20.086, -10.84 and 20.086 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
