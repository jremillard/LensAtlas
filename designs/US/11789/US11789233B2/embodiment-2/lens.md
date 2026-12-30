# Wide-angle lens for laser ranging, 3.51 mm, 940 nm

- lens: US11789233B2/embodiment-2
- source: US11789233B2
- example: Table 4 in text.md
- type: lidar lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.51
- wavelength_um: 0.94
- reading: AI

## Description

Very fast wide-angle lens for a laser distance sensor (lidar) at 940 nm, with one glass lens or two
and plastic aspheric lenses. By Jenoptik Optical Systems GmbH, from the patent "Objective, use of an
objective, measurement system comprising an objective and use of a bi-aspherical plastic lens in an
objective". The light meets the image nearly at right angles, so a narrow color filter can stand in
front of the sensor. It can also project a laser pattern.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 940 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: 5.2300 mm diameter at the stop.
- Field: image heights up to 5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.924016 | 1.57069 | 1.5084 | element 1 |
| 2 | 4.904248 | 4.490025 | air |  |
| 3 | 26.365451 | 1.040302 | 1.523 | element 2, asphere |
| 4 | 6.865847 | 2.271235 | air | asphere |
| 5 | infinity | 0.068453 | air |  |
| 6 | 493.296366 | 6.836047 | 1.878 | element 3 |
| 7 | -7.80849 | 0.2 | air |  |
| 8 | 8.080616 | 5.129109 | 1.523 | element 4, asphere |
| 9 | 18.165906 | 1.396368 | air | asphere |
| 10 | 6.328728 | 1.79442 | 1.523 | element 5, asphere |
| 11 | 26.365451 | 2.68 | air | to the image, asphere |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.064E-03 | -1.839E-04 | 7.5156E-06 | -3.2934E-07 | 7.6917E-09 | 0 | 0 |
| 4 | 0 | 4.114E-03 | -6.2569E-05 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | -3.2401E-04 | 2.8561E-05 | -2.8433E-06 | 1.781E-07 | -7.0211E-09 | 1.5061E-10 | -1.3976E-12 |
| 9 | 0 | -2.2771E-03 | 1.2112E-04 | -7.6327E-06 | 4.4701E-07 | -1.8247E-08 | 4.0458E-10 | -3.7038E-12 |
| 10 | 0 | -2.4015E-03 | -8.7228E-05 | 2.5882E-06 | 0 | 0 | 0 | 0 |
| 11 | 0 | 1.3413E-03 | -3.044E-04 | 3.2103E-05 | -2.6772E-06 | 1.8024E-07 | -7.128E-09 | 1.2002E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | at 940 nm | 3.51 | mm | 0.02 | printed | Table 4 in text.md |
| f1 | focal length of lens 1, alone in air | at 940 nm | -13.03 | mm | 0.05 | printed | Table 4 in text.md |
| f2 | focal length of lens 2, alone in air | at 940 nm | -18.08 | mm | 0.05 | printed | Table 4 in text.md |
| f3 | focal length of lens 3, alone in air | at 940 nm | 8.81 | mm | 0.05 | printed | Table 4 in text.md |
| f4 | focal length of lens 4, alone in air | at 940 nm | 23.69 | mm | 0.05 | printed | Table 4 in text.md |
| f5 | focal length of lens 5, alone in air | at 940 nm | 15.45 | mm | 0.05 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices for the d line: 1.5168 (Glass 1), 1.5300 (Polymer 1 to 3), 1.9037
  (Glass 2). Its focal lengths belong to the design wavelength of 940 nm, which the text names. With
  the printed indices all of them come out 1.5 to 3 percent short and the image 0.2 to 0.3 mm in
  front of its place.
- The indices in the table are therefore calculated from the printed focal lengths of the single
  lenses. One value for each material fits all lenses of all four examples: 1.5084, 1.523 and 1.878.
  The focal length (3.506) and the image place then follow too.
- Beams through 95 percent of the stop at 0, 20, 40, 60 degrees meet within 0.018 mm (rms) at the
  printed image plane.
- The free radii of the lenses are printed in the patent. The aperture above is the printed free
  radius of the diaphragm; the text asks for F/1.3 or faster.
- The table was read by an AI from the text of the patent and traced before it was taken.
