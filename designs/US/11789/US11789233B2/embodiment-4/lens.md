# Wide-angle lens for laser ranging, 12.64 mm, 905 nm

- lens: US11789233B2/embodiment-4
- source: US11789233B2
- example: Table 10 in text.md
- type: lidar lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.64
- wavelength_um: 0.905
- reading: AI

## Description

Very fast wide-angle lens for a laser distance sensor (lidar) at 905 nm, with one glass lens or two
and plastic aspheric lenses. By Jenoptik Optical Systems GmbH, from the patent "Objective, use of an
objective, measurement system comprising an objective and use of a bi-aspherical plastic lens in an
objective". The light meets the image nearly at right angles, so a narrow color filter can stand in
front of the sensor. It can also project a laser pattern.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 905 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Aperture: 17.5400 mm diameter at the stop.
- Field: image heights up to 8.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.188174 | 6 | 1.523 | element 1, asphere |
| 2 | -8.35066 | 0.663085 | air | asphere |
| 3 | infinity | 0.1 | air |  |
| 4 | 9.327281 | 6 | 1.523 | element 2, asphere |
| 5 | 10.451651 | 6.213997 | air | asphere |
| 6 | 97.655164 | 7 | 1.8175 | element 3 |
| 7 | -33.03423 | 0.1 | air |  |
| 8 | 10.465107 | 6 | 1.523 | element 4, asphere |
| 9 | 24.825405 | 5.643037 | air | to the image, asphere |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.753519 | 3.2627E-05 | 1.4596E-06 | -1.3738E-08 | 5.7568E-11 | -9.5057E-14 | 0 |
| 2 | -1.279765 | 3.122E-04 | -1.0671E-06 | 1.1099E-08 | -7.0163E-11 | 2.954E-13 | 0 |
| 4 | -1.24273 | -1.9211E-04 | 1.5774E-06 | -1.3278E-08 | 7.5324E-11 | -2.7316E-13 | 0 |
| 5 | -8.448702 | -1.5813E-04 | 4.9644E-07 | 1.9398E-09 | -5.6079E-11 | 3.3197E-13 | -9.2673E-16 |
| 8 | -8.196975 | 7.5321E-04 | -1.7029E-05 | 2.9885E-07 | -3.311E-09 | 1.3902E-11 | 0 |
| 9 | -20 | 3.7068E-04 | -6.5538E-06 | 1.8875E-07 | -4.2876E-09 | 3.368E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | at 905 nm | 12.64 | mm | 0.02 | printed | Table 10 in text.md |
| f1 | focal length of lens 1, alone in air | at 905 nm | -966.18 | mm | 1.9 | printed | Table 10 in text.md |
| f3 | focal length of lens 3, alone in air | at 905 nm | 30.94 | mm | 0.05 | printed | Table 10 in text.md |
| f4 | focal length of lens 5, alone in air | at 905 nm | 30.26 | mm | 0.05 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices for the d line: 1.5300 (Polymer 1 to 3), 1.8467 (Glass 1). Its focal
  lengths belong to the design wavelength of 905 nm, which the text names. With the printed indices
  all of them come out 1.5 to 3 percent short and the image 0.2 to 0.3 mm in front of its place.
- The indices in the table are therefore calculated from the printed focal lengths of the single
  lenses. One value for each material fits all lenses of all four examples: 1.523 and 1.8175. The
  focal length (12.638) and the image place then follow too.
- Beams through 95 percent of the stop at 0, 10, 20, 30 degrees meet within 0.039 mm (rms) at the
  printed image plane.
- The free radii of the lenses are printed in the patent. The aperture above is the printed free
  radius of the diaphragm; the text asks for F/1.3 or faster.
- The printed focal length of the second lens, f2 = 17.84, does not follow from its radii (58.53).
  It is that of a lens with a plane rear side, so it is left out below.
- The table was read by an AI from the text of the patent and traced before it was taken.
