# Miniature camera lens, 5 elements, 4.15 mm

- lens: US8982478B2/example-11
- source: US8982478B2
- example: Example 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.15
- f_number: 2.4
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
4.15 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.169 | air | stop |
| 2 | 1.635 | 0.737 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 25.3333 | 0.103 | air | asphere |
| 4 | 10.7316 | 0.375 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.5832 | 0.258 | air | asphere |
| 6 | 8.9577 | 0.374 | 1.53391 / 55.89 | element 3, asphere |
| 7 | -37.9403 | 0.492 | air | asphere |
| 8 | -2.8162 | 0.366 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -4.223 | 0.154 | air | asphere |
| 10 | 1.1126 | 0.49 | 1.53391 / 55.89 | element 5, asphere |
| 11 | 1.0205 | 0.543 | air | asphere |
| 12 | infinity | 0.3 | 1.567 / 37.8 |  |
| 13 | infinity | 0.614 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -22.9582 | -1.21022E-02 | 8.03312E-01 | -8.71179E-01 | 1.46552E+00 | -1.58221E+01 | 6.1729E+01 | -1.17946E+02 |
| 3 | -4929.68 | -1.8631E-02 | -9.78839E-06 | 3.44556E-01 | -1.93284E+00 | 4.09678E+00 | -3.48455E+00 | 1.36136E+00 |
| 4 | -82.6644 | 8.17092E-04 | -5.57234E-02 | -1.19415E-01 | 1.85924E+00 | -7.50414E+00 | 1.437E+01 | -1.05043E+01 |
| 5 | -1.401701 | 3.63414E-02 | -2.21624E-01 | 6.01915E-01 | -8.61017E-01 | 5.58127E-01 | 5.34538E-01 | -1.02552E+00 |
| 6 | -113.139 | -1.92337E-01 | 9.38999E-01 | -2.63569E+00 | 3.75981E+00 | -3.25225E+00 | 1.54145E+00 | -1.49115E+00 |
| 7 | -432.066 | 1.8305E-02 | -1.35588E-01 | 8.34067E-01 | -1.9916E+00 | 1.08626E+00 | 6.81015E-01 | 6.06394E-01 |
| 8 | -76.4596 | -1.65724E-01 | 7.23681E-01 | -1.07528E+00 | 1.18613E+00 | -6.93265E-01 | -8.99071E-01 | 8.96294E-01 |
| 9 | -21.8764 | -3.5504E-02 | -4.59736E-01 | 1.66709E+00 | 2.19588E-01 | -7.70035E+00 | 1.44667E+01 | -1.40305E+01 |
| 10 | -34.0219 | 5.88465E-01 | -7.86054E-01 | -1.53939E-01 | 8.77829E-01 | -5.54381E-01 | -1.93577E-01 | 3.50534E-01 |
| 11 | -4.51698 | 2.4713E-01 | -1.39204E+00 | 3.47536E+00 | -5.43193E+00 | 5.00595E+00 | -2.42301E+00 | 3.0731E-01 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 1.19215E+02 | -5.3504E+01 | 2.59856E+00 | -1.26636E+01 | 3.08077E+01 | -1.98841E+01 | 4.23934E+00 |
| 3 | -5.36785E+00 | 1.10828E+01 | -6.52173E+00 | -2.13808E+00 | 2.83573E+00 | 2.67134E-01 | -6.03158E-01 |
| 4 | -3.03402E+00 | -6.28415E-01 | 2.31469E+01 | -2.77638E+01 | 9.71E+00 | 1.91802E+00 | -1.42796E+00 |
| 5 | 7.47934E-01 | -1.8551E+00 | 3.04592E+00 | -1.63757E+00 | -3.17785E-01 | 6.84773E-01 | -2.38178E-01 |
| 6 | 4.97118E+00 | -5.93314E+00 | -9.03967E-02 | 4.80527E+00 | -3.49131E+00 | 1.15868E+00 | -1.76781E-01 |
| 7 | -2.48523E+00 | 9.99613E-01 | 7.4914E-01 | -4.24346E-01 | 7.38232E-02 | -1.93287E-01 | 1.11829E-01 |
| 8 | 1.01176E+00 | -1.16568E+00 | -3.35923E-01 | 6.93027E-01 | -1.66717E-01 | -4.62973E-02 | 1.83623E-02 |
| 9 | 9.87611E+00 | -8.9855E+00 | 1.06706E+01 | -9.53722E+00 | 5.18911E+00 | -1.538E+00 | 1.9073E-01 |
| 10 | -1.14057E-01 | 1.96866E-02 | -2.05451E-02 | 6.1802E-03 | 2.35008E-03 | -1.1705E-03 | 1.08467E-04 |
| 11 | 1.43176E-01 | 8.79539E-02 | -1.39558E-01 | 5.2215E-02 | -4.83535E-03 | -1.24946E-03 | 2.34435E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.15 | mm | 0.0166 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.33 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
