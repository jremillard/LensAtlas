# Wide-angle lens, 3 elements, 1.007 mm, f/4.01

- lens: US9468358B2/example-3
- source: US9468358B2
- example: Example 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.007
- f_number: 4.01
- half_field_deg: 54.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Objective lens for an endoscope and
endoscope". It has 3 elements and 4 aspheric surfaces. The focal length is 1.007 mm at f/4.01, with
a half field of 54.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.7613 | 0.4012 | 1.6893 / 53.06 | element 1 |
| 2 | 0.5359 | 0.3143 | air | asphere |
| 3 | infinity | 0.0468 | air | stop |
| 4 | 1.595 | 0.6954 | 1.53389 / 55.96 | element 2, asphere |
| 5 | -0.604 | 0.2675 | air | asphere |
| 6 | 4.813 | 0.5617 | 1.53389 / 55.96 | element 3, asphere |
| 7 | infinity | 0.672 | air |  |
| 8 | infinity | 0.9361 | 1.51633 / 64.14 |  |
| 9 | infinity | -0.06789 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.1961217E-05 | 1.1503303E+00 | -1.0655965E-01 | 2.1161106E-01 | -2.3103888E+01 | 1.7371588E+02 | -2.2967349E+02 |
| 4 | 0 | 3.1371977E-02 | -3.3228165E-01 | 7.5043741E-01 | -5.0185465E-02 | 1.6314402E+01 | -1.7741537E+02 | 2.9432503E+02 |
| 5 | -0.68446242 | -1.2368432E-01 | 3.0322143E+00 | -4.1331675E+01 | 3.714494E+02 | -2.1432963E+03 | 7.0813612E+03 | -7.6903606E+03 |
| 6 | 5.6843897 | -1.2386599E-01 | 1.7935775E+00 | -1.0551953E+01 | 2.7602711E+01 | 5.0718454E+01 | -6.0202414E+02 | 1.7612415E+03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | -2.4972943E+03 | 1.7509356E+04 | -3.1936225E+04 | -1.0746938E+05 | 6.5802228E+05 | -1.281876E+06 | 9.2016948E+05 |
| 4 | 3.3678056E+03 | -7.5971787E+03 | -3.164609E+05 | 3.2444467E+06 | -1.4457665E+07 | 3.218621E+07 | -2.9262433E+07 |
| 5 | -2.8185421E+04 | 8.1875586E+04 | 1.6906157E+05 | -1.2472373E+06 | 2.7007605E+06 | -2.7563092E+06 | 1.1287395E+06 |
| 6 | -2.2101481E+03 | 1.3052921E+03 | -3.1067129E+03 | 8.5032097E+03 | -7.9261937E+03 | 5.4012222E+02 | 1.8125138E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.007 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -0.798 | mm | 0.00638 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.221 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 1.58765). The patent means something else, or the number was misread.
