# Wide-angle lens for laser ranging, 13.01 mm, 905 nm

- lens: US11789233B2/embodiment-3
- source: US11789233B2
- example: Table 7 in text.md
- type: lidar lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.01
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
- Aperture: 17.6711 mm diameter at the stop.
- Field: image heights up to 7.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.230944 | 5.701835 | 1.523 | element 1, asphere |
| 2 | -8.896737 | 1.577207 | air | asphere |
| 3 | infinity | 0.1 | air |  |
| 4 | 9.24663 | 5.998586 | 1.523 | element 2, asphere |
| 5 | 9.519479 | 7.127095 | air | asphere |
| 6 | 18.050311 | 8.511258 | 1.8175 | element 3 |
| 7 | infinity | 0.234272 | air |  |
| 8 | 9.856429 | 3.999862 | 1.523 | element 4, asphere |
| 9 | 15.549429 | 6.05 | air | to the image, asphere |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.560057 | 5.3091E-05 | 1.989E-06 | -3.0424E-08 | 2.4762E-10 | -1.2391E-12 | 3.6987E-15 | -5.1645E-18 |
| 2 | -0.969566 | 2.7298E-04 | 3.4469E-06 | -1.2549E-07 | 2.5971E-09 | -3.1175E-11 | 1.9796E-13 | -5.0661E-16 |
| 4 | -1.104189 | -2.6562E-04 | 3.4788E-06 | -4.9384E-08 | 4.8536E-10 | -2.7529E-12 | 6.7391E-15 | -4.489E-18 |
| 5 | -4.302363 | -3.0131E-04 | 5.9167E-06 | -1.1209E-07 | 1.362E-09 | -9.9515E-12 | 3.8787E-14 | -6.2599E-17 |
| 8 | -1.608437 | 1.2814E-04 | 5.7453E-06 | -4.7252E-07 | 1.523E-08 | -3.0286E-10 | 2.9497E-12 | -1.0681E-14 |
| 9 | -6.018323 | 6.8157E-04 | -1.3795E-05 | 8.8297E-07 | -3.8027E-08 | 7.6878E-10 | -7.8042E-12 | 3.4208E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | at 905 nm | 13.01 | mm | 0.02 | printed | Table 7 in text.md |
| f1 | focal length of lens 1, alone in air | at 905 nm | -149.85 | mm | 1.9 | printed | Table 7 in text.md |
| f3 | focal length of lens 3, alone in air | at 905 nm | 22.08 | mm | 0.05 | printed | Table 7 in text.md |
| f4 | focal length of lens 5, alone in air | at 905 nm | 41.43 | mm | 0.05 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices for the d line: 1.5300 (Polymer 1 to 3), 1.8467 (Glass 1). Its focal
  lengths belong to the design wavelength of 905 nm, which the text names. With the printed indices
  all of them come out 1.5 to 3 percent short and the image 0.2 to 0.3 mm in front of its place.
- The indices in the table are therefore calculated from the printed focal lengths of the single
  lenses. One value for each material fits all lenses of all four examples: 1.523 and 1.8175. The
  focal length (13.013) and the image place then follow too.
- Beams through 95 percent of the stop at 0, 10, 20, 30 degrees meet within 0.066 mm (rms) at the
  printed image plane.
- The free radii of the lenses are printed in the patent. The aperture above is the printed free
  radius of the diaphragm; the text asks for F/1.3 or faster.
- The printed focal length of the second lens, f2 = 17.67, does not follow from its radii (72.15).
  It is that of a lens with a plane rear side, so it is left out below.
- The table was read by an AI from the text of the patent and traced before it was taken.
